#!/usr/bin/env python3
"""Verify every mind formalization in `minds/<slug>/`.

Enforces the strict 3-artifact 1-mind-per-folder contract (`FORMALIZATION.md`,
`MANIFEST.md`, `mind.py`), validates `MindSpec` + `%OpenRouter.stub`, runs
static GitHub GFM math linting across all Markdown files, and executes every
mind's `selftest()`.

Usage:
    python3 check.py --selftest
    python3 check.py --list
    python3 check.py --form
    python3 check.py --mind openai-gpt-6-3-astra
    python3 check.py --tier executable
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path
import re
import sys
import time

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parent
MINDS_DIR = ROOT / "minds"

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from common.protocol import (  # noqa: E402
    MindSpec,
    SelftestReport,
    format_form_entry,
    validate_spec,
)

REQUIRED_FORMALIZATION_HEADINGS = (
    "## Formal Definition",
    "## OpenRouter Stub",
    "## Faithfulness Boundary",
    "## Executable Witness",
)

REQUIRED_MANIFEST_HEADINGS = (
    "## First Principles (25%)",
    "## Brute Fact (25%)",
    "## Abstraction (50%)",
    "## Feynman Check",
)


def discover_mind_dirs(only_slug: str | None = None) -> list[Path]:
    if not MINDS_DIR.is_dir():
        raise FileNotFoundError(f"Missing minds directory: {MINDS_DIR}")
    dirs = sorted(
        p for p in MINDS_DIR.iterdir() if p.is_dir() and not p.name.startswith(".")
    )
    if only_slug is not None:
        dirs = [p for p in dirs if p.name == only_slug]
        if not dirs:
            raise ValueError(f"Unknown mind slug: {only_slug!r}")
    return dirs


def verify_folder_layout(mind_dir: Path) -> list[str]:
    """Enforce exact 3-artifact folder layout: FORMALIZATION.md, MANIFEST.md, mind.py."""
    entries = sorted(
        p.name
        for p in mind_dir.iterdir()
        if p.name != "__pycache__" and not p.name.startswith(".")
    )
    expected = ["FORMALIZATION.md", "MANIFEST.md", "mind.py"]
    if entries != expected:
        return [
            f"folder layout invariant violated: expected {expected!r}, found {entries!r}"
        ]
    return []


def load_mind_module(mind_dir: Path):
    module_path = mind_dir / "mind.py"
    mod_name = f"minds_{mind_dir.name.replace('-', '_')}"
    spec = importlib.util.spec_from_file_location(mod_name, module_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load module spec for {module_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = module
    spec.loader.exec_module(module)
    return module


def verify_gfm_math_rendering(md_path: Path) -> list[str]:
    """Static guard for GitHub GFM math & inline-symbol rendering."""
    text = md_path.read_text(encoding="utf-8")
    errors: list[str] = []
    in_fence = False
    for lineno, line in enumerate(text.splitlines(), 1):
        stripped = line.lstrip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if "$$" in line:
            errors.append(f"{md_path.name}:{lineno}: use fenced ```math instead of $$")
        is_table = stripped.startswith("|") and stripped.endswith("|")
        for m in re.finditer(r"\$`([^`\n]+?)`\$", line):
            body = m.group(1)
            if "<" in body or ">" in body:
                errors.append(
                    f"{md_path.name}:{lineno}: use \\lt/\\gt instead of </> in math"
                )
            if is_table and re.search(r"(?<!\\)\|", body):
                errors.append(
                    f"{md_path.name}:{lineno}: raw '|' inside table math; use \\vert or \\mid"
                )
        cleaned = re.sub(r"\$`[^`\n]+?`\$", "", line)
        cleaned = re.sub(r"`[^`\n]+?`", "", cleaned)
        if re.search(r"(?<!\\)\$", cleaned):
            errors.append(
                f"{md_path.name}:{lineno}: unprotected '$' outside $`...`$"
            )
    return errors


def verify_markdown(mind_dir: Path, spec: MindSpec) -> list[str]:
    errors: list[str] = []
    md_path = mind_dir / "FORMALIZATION.md"
    if not md_path.is_file():
        errors.append(f"missing {md_path.name}")
    else:
        text = md_path.read_text(encoding="utf-8")
        if len(text.strip()) < 180:
            errors.append("FORMALIZATION.md is unexpectedly short")
        for heading in REQUIRED_FORMALIZATION_HEADINGS:
            if heading not in text:
                errors.append(f"FORMALIZATION.md missing required section {heading!r}")
        if spec.tier.value not in text:
            errors.append(
                f"FORMALIZATION.md does not mention tier {spec.tier.value!r}"
            )
        if spec.spike not in text:
            errors.append(f"FORMALIZATION.md does not mention spike {spec.spike!r}")
        errors.extend(verify_gfm_math_rendering(md_path))

    manifest_path = mind_dir / "MANIFEST.md"
    if not manifest_path.is_file():
        errors.append(f"missing {manifest_path.name}")
    else:
        mtext = manifest_path.read_text(encoding="utf-8")
        if len(mtext.strip()) < 300:
            errors.append("MANIFEST.md is unexpectedly short")
        for heading in REQUIRED_MANIFEST_HEADINGS:
            if heading not in mtext:
                errors.append(f"MANIFEST.md missing required section {heading!r}")
        errors.extend(verify_gfm_math_rendering(manifest_path))
    return errors


def check_mind(
    mind_dir: Path, run_selftest: bool, only_tier: str | None = None
) -> tuple[bool | None, str, int, MindSpec | None]:
    slug = mind_dir.name
    layout_errors = verify_folder_layout(mind_dir)
    if layout_errors:
        return False, f"FAIL {slug}: " + "; ".join(layout_errors), 0, None

    t0 = time.perf_counter()
    try:
        mod = load_mind_module(mind_dir)
    except Exception as exc:
        return False, f"FAIL {slug}: import error: {exc}", 0, None

    if not hasattr(mod, "SPEC"):
        return False, f"FAIL {slug}: missing SPEC export", 0, None
    if not hasattr(mod, "OPENROUTER_STUB"):
        return False, f"FAIL {slug}: missing OPENROUTER_STUB export", 0, None
    spec: MindSpec = mod.SPEC
    if only_tier is not None and spec.tier.value != only_tier:
        return None, "", 0, spec

    errors = validate_spec(spec, expected_slug=slug)
    if mod.OPENROUTER_STUB is not spec.openrouter:
        errors.append("OPENROUTER_STUB must alias SPEC.openrouter")
    errors.extend(verify_markdown(mind_dir, spec))
    if errors:
        return False, f"FAIL {slug}: " + "; ".join(errors), 0, spec

    if not run_selftest:
        flag = " " if spec.openrouter.on_openrouter else "?"
        return (
            True,
            f"SPEC {slug:<44} [{spec.tier.value:<10}] ({flag} {spec.spike:<18}) — {spec.model_id}",
            0,
            spec,
        )

    if not hasattr(mod, "selftest") or not callable(mod.selftest):
        return False, f"FAIL {slug}: missing callable selftest()", 0, spec

    try:
        report = mod.selftest()
    except Exception as exc:
        return False, f"FAIL {slug}: selftest raised {type(exc).__name__}: {exc}", 0, spec

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    if not isinstance(report, SelftestReport):
        return False, f"FAIL {slug}: selftest() must return SelftestReport", 0, spec
    if report.slug != slug:
        return False, f"FAIL {slug}: report.slug {report.slug!r} != {slug!r}", 0, spec
    if not report.passed or report.checks < 1:
        return False, f"FAIL {slug}: selftest failed ({report.summary})", 0, spec

    return (
        True,
        f"PASS {slug:<44} [{spec.tier.value:<10}] "
        f"({report.checks:>2} checks, {elapsed_ms:5.1f} ms) — {report.summary}",
        report.checks,
        spec,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify wetwarehq/minds formalizations and OpenRouter stubs."
    )
    parser.add_argument(
        "--selftest",
        action="store_true",
        help="Validate 3-artifact layout, specs, Markdown docs, and execute every selftest().",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List all minds, tiers, and pseudotype spikes without executing selftests.",
    )
    parser.add_argument(
        "--form",
        action="store_true",
        help="Emit canonical FORM ( model, spike ) { ... }; across all minds.",
    )
    parser.add_argument(
        "--mind",
        type=str,
        default=None,
        help="Verify only a single mind slug.",
    )
    parser.add_argument(
        "--tier",
        type=str,
        choices=("executable", "bounded", "spec-only"),
        default=None,
        help="Filter verification/listing to one formalization tier.",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Print only failures and the final summary line.",
    )
    args = parser.parse_args(argv)
    run_selftest = args.selftest or (not args.list and not args.form)

    dirs = discover_mind_dirs(args.mind)
    failures = 0
    checked = 0
    total_checks = 0
    form_specs: list[MindSpec] = []

    if args.mind is None and not args.form:
        for root_md in (
            ROOT / "README.md",
            ROOT / "SPEC.md",
            ROOT / "PSEUDOTYPES.md",
            ROOT / "specs" / "DSM-VI-AI.md",
        ):
            if root_md.is_file():
                doc_errs = verify_gfm_math_rendering(root_md)
                if doc_errs:
                    print(f"FAIL {root_md.name}: " + "; ".join(doc_errs))
                    failures += 1

    for d in dirs:
        ok, line, checks, spec = check_mind(
            d, run_selftest=run_selftest, only_tier=args.tier
        )
        if ok is None:
            continue
        checked += 1
        if not ok:
            print(line)
            failures += 1
        else:
            total_checks += checks
            if args.form and spec is not None:
                form_specs.append(spec)
            elif not args.quiet:
                print(line)

    if args.form:
        print("FORM ( model, spike ) {")
        for s in sorted(form_specs, key=lambda x: (not x.openrouter.on_openrouter, x.model_id)):
            print(f"  {format_form_entry(s)}")
        print("};")
        return 1 if failures else 0

    print("-" * 88)
    if run_selftest:
        print(
            f"Summary: {checked - failures}/{checked} minds passed "
            f"({total_checks} assertions executed, {failures} failures)."
        )
    else:
        print(f"Summary: {checked} minds catalogued ({failures} schema failures).")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
