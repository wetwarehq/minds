#!/usr/bin/env python3
"""Sync `minds/<slug>/` formalizations, `%OpenRouter.stub`, `PSEUDOTYPES.md`, and `README.md`.

Pulls all five OpenRouter catalog surfaces (`/api/v1/models`, `/images/models`,
`/videos/models`, `/embeddings/models`, `/rerank/models`) — either live or from
a local snapshot directory — merges empirical DSM-VI-AI shards (`shards/index.json`)
and off-OpenRouter (`?`) preview standouts, and writes the 3-artifact folder
contract (`FORMALIZATION.md`, `MANIFEST.md`, `mind.py`) for every mind.

Usage:
    python3 scripts/sync_openrouter.py --cache-dir /workspace/hermes/cache/scratch/or
    python3 scripts/sync_openrouter.py --live
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import shutil
import sys
import urllib.request
from typing import Any

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parent.parent
MINDS_DIR = ROOT / "minds"
SHARDS_INDEX = ROOT / "shards" / "index.json"
SNAPSHOT_DATE = "2026-12-14"

OPENROUTER_CATALOG_URLS: tuple[tuple[str, str, str], ...] = (
    ("chat", "models.json", "https://openrouter.ai/api/v1/models"),
    ("image", "images.json", "https://openrouter.ai/api/v1/images/models"),
    ("video", "videos.json", "https://openrouter.ai/api/v1/videos/models"),
    ("embedding", "embeddings.json", "https://openrouter.ai/api/v1/embeddings/models"),
    ("rerank", "rerank.json", "https://openrouter.ai/api/v1/rerank/models"),
)

ENDPOINT_ENUM_BY_KIND = {
    "chat": "OpenRouterEndpoint.CHAT",
    "image": "OpenRouterEndpoint.IMAGES",
    "video": "OpenRouterEndpoint.VIDEOS",
    "embedding": "OpenRouterEndpoint.EMBEDDINGS",
    "rerank": "OpenRouterEndpoint.RERANK",
    "none": "OpenRouterEndpoint.NONE",
}

ENDPOINT_PATH_BY_KIND = {
    "chat": "/api/v1/chat/completions",
    "image": "/api/v1/images/generations",
    "video": "/api/v1/videos",
    "embedding": "/api/v1/embeddings",
    "rerank": "/api/v1/rerank",
    "none": "",
}

# Hand-curated pseudotype intelligence spikes for frontier, specialist, creative & sharded minds.
# Format: model_id -> (spike, spike_rationale)
CURATED_SPIKES: dict[str, tuple[str, str]] = {
    # User examples & flagship frontier minds
    "openai/gpt-6.3-astra": (
        "worlds",
        "One-shot interactive 3D browser worlds, physics sandboxes, playable games, and physical engineering with persistent reasoning and native audio/video understanding.",
    ),
    "openai/gpt-6.2-astra": (
        "engineering",
        "Flagship real-world engineering, scientific synthesis, and multi-step codebase problem solving.",
    ),
    "openai/gpt-6.2-astra-pro": (
        "deep-engineering",
        "Pro-mode extended reasoning tier of GPT-6.2 Astra for hardest scientific and engineering tasks.",
    ),
    "openai/gpt-6.2-sol": (
        "workhorse",
        "Empirically DSM-VI-AI sharded everyday frontier baseline balancing speed, versatility, and low LPFS-1 impairment.",
    ),
    "openai/gpt-6.2-sol-pro": (
        "workhorse-pro",
        "Extended reasoning Pro tier of GPT-6.2 Sol for higher-reliability everyday problem solving.",
    ),
    "openai/gpt-5.6-cyber": (
        "vulns",
        "Purpose-trained defensive cybersecurity model for vulnerability research, exploit validation, and security auditing.",
    ),
    "openai/gpt-audio": (
        "voice",
        "Native speech-to-speech audio generation and understanding with upgraded voice consistency.",
    ),
    "openai/gpt-audio-mini": (
        "voice-mini",
        "Low-latency, low-cost native speech-to-speech audio interaction.",
    ),
    "openai/gpt-oss-safeguard-20b": (
        "guardrails",
        "Open-weight 20B policy-enforcement and safety-classification safeguard model.",
    ),
    "openai/gpt-image-2.6-sunburst": (
        "dense-layouts",
        "Precision image generation and editing optimized for text-heavy layouts, dense compositions, and multi-turn consistency.",
    ),
    "openai/gpt-image-2.6-flare": (
        "fast-image",
        "High-speed interactive image generation and editing tier in the GPT Image 2.6 family.",
    ),
    "openai/gpt-image-2.5-sunburst": (
        "detail-image",
        "Precision-oriented image synthesis and iterative editing tier in the GPT Image 2.5 family.",
    ),
    "openai/gpt-image-2.5-flare": (
        "rapid-image",
        "Latency-optimized image generation tier in the GPT Image 2.5 family.",
    ),
    # Anthropic
    "anthropic/claude-fable-5.2": (
        "migrations",
        "Anthropic's strongest public flagship for multi-hour open-ended software migrations and hardest technical reasoning.",
    ),
    "anthropic/claude-fable-5.1": (
        "long-horizon",
        "Extended autonomous engineering and complex technical synthesis across 1M context.",
    ),
    "anthropic/claude-fable-5": (
        "hard-coding",
        "First-generation Fable flagship targeting open-ended multi-hour technical tasks.",
    ),
    "anthropic/claude-mythos-5.2": (
        "cyber-bio",
        "Verified-organization edition of Fable 5.2 dedicated to defensive cybersecurity and life-sciences verification.",
    ),
    "anthropic/claude-mythos-5.1": (
        "cyber-defense",
        "Verified-organization Mythos 5.1 checkpoint for defensive vulnerability discovery and security scanning.",
    ),
    "anthropic/claude-mythos-5": (
        "cyber-audit",
        "Verified-organization Mythos 5 checkpoint for defensive security analysis.",
    ),
    "anthropic/claude-opus-5.5": (
        "codebases",
        "Empirically DSM-VI-AI sharded flagship excelling at multi-step changes in large codebases and parametric CAD (96.2% BenchCAD).",
    ),
    "anthropic/claude-sonnet-5.5": (
        "features",
        "Fast, well-scoped daily engineering for shipping features, fixing bugs, and clean code reviews.",
    ),
    "anthropic/claude-haiku-5.5": (
        "subagents",
        "Ultra-fast, low-cost high-volume execution for subagent swarms, summarization, and browser use.",
    ),
    # Google
    "google/gemini-4-carbon": (
        "science",
        "Deepest Google frontier reasoning across scientific research, multimodal Office/OpenDocument analysis, and long decode.",
    ),
    "google/gemini-4-argon": (
        "math-reasoning",
        "Deep mathematical, scientific, and accounting reasoning frontier (transitioning to Gemini 4 Carbon).",
    ),
    "google/gemini-4-neon": (
        "terminal",
        "Empirically DSM-VI-AI sharded mid-priced fast Gemini 4 model optimized for repository and terminal coding.",
    ),
    "google/gemini-4-hydrogen": (
        "high-throughput",
        "High-efficiency workhorse Gemini 4 model for high-volume agentic workflows and multi-model routing.",
    ),
    "google/gemini-nano-banana-3": (
        "alpha-layers",
        "Image generation and editing with native alpha transparency, layer decomposition, and object segmentation up to 8K.",
    ),
    "google/gemini-nano-banana-2.1": (
        "image-edit",
        "Fast conversational multimodal image generation and editing.",
    ),
    "google/gemini-omni-1.2-flash": (
        "omni-video",
        "Native multimodal video generation and editing up to 15 seconds with synchronized audio.",
    ),
    "google/gemini-omni-1.1-flash": (
        "clip-edit",
        "Native multimodal text/image-to-video generation with first-and-last frame control.",
    ),
    "google/lyria-3-pro-preview": (
        "music",
        "Full-length 48kHz high-fidelity song generation from text and image prompts.",
    ),
    "google/lyria-3-clip-preview": (
        "music-clips",
        "Short-form 48kHz musical cue and clip synthesis from text or image prompts.",
    ),
    "google/veo-3.1": (
        "cinema-audio",
        "Production-grade 1080p video generation with native synchronized audio and physical fidelity.",
    ),
    "google/veo-3.1-fast": (
        "fast-cinema",
        "Mid-tier speed/fidelity video generation with native synchronized audio.",
    ),
    "google/veo-3.1-lite": (
        "volume-video",
        "Cost-optimized high-volume video synthesis with synchronized audio.",
    ),
    # xAI / SpaceXSI
    "x-ai/grok-4.7": (
        "research",
        "High-throughput (~99 tok/s) frontier research (89.5% LiveBench Research) and self-verifying long-running SWE.",
    ),
    "x-ai/grok-4.20-multi-agent": (
        "swarms",
        "Native parallel multi-agent collaboration for deep research and coordinated tool synthesis.",
    ),
    "x-ai/grok-4.20": (
        "low-hallucination",
        "High-speed reasoning with strict prompt adherence and minimal factual hallucination.",
    ),
    "x-ai/grok-imagine-image-2.0": (
        "imagine-image",
        "Reference-conditioned image synthesis and iterative editing.",
    ),
    "x-ai/grok-imagine-video-1.5": (
        "directed-video",
        "Subject-directed text and start-frame video synthesis.",
    ),
    # DeepSeek
    "deepseek/deepseek-v4.1-flash-1214": (
        "computer-use",
        "Causal Encoder-Decoder MoE updated Dec 14 for parallel tool calls, coding agents, and computer use at extreme cost efficiency.",
    ),
    "deepseek/deepseek-v4.1-flash-1017": (
        "value-agents",
        "Cost-per-task leader (USD 0.195/task on LiveBench 2.0) on sparse CED MoE.",
    ),
    "deepseek/deepseek-v4.1-flash": (
        "ced-moe",
        "First Causal Encoder-Decoder sparse MoE activating 8B input / 16B output parameters.",
    ),
    "deepseek/deepseek-v4-pro-0813": (
        "open-frontier",
        "Large-scale open-weight MoE frontier reasoning checkpoint.",
    ),
    "deepseek/deepseek-r1-0528": (
        "open-reasoning",
        "Milestone open-weight reinforcement-learned chain-of-thought reasoner.",
    ),
    # Moonshot
    "moonshotai/kimi-k3.1-pro": (
        "cad-3d",
        "3T open-weight multimodal flagship excelling at parametric CAD/Blender 3D (92.7% BenchCAD), financial reconciliation (100%), and 1M-context coding.",
    ),
    "moonshotai/kimi-k3": (
        "open-3t",
        "2.8T open-weight multimodal reasoner leading accounting month-end close and long-horizon knowledge work.",
    ),
    "moonshotai/kimi-k2.7-code": (
        "long-code",
        "End-to-end multimodal MoE coding specialist over long repositories.",
    ),
    "moonshotai/kimi-k2.6": (
        "ui-coding",
        "Coding-driven UI/UX generation and multi-agent orchestration.",
    ),
    "moonshotai/kimi-k2.5": (
        "visual-code",
        "Visual coding and self-directed agent swarm execution.",
    ),
    # Qwen
    "qwen/qwen4-max": (
        "long-video",
        "Flagship 1M-context native text, image, and video reasoning model with default-on thinking.",
    ),
    "qwen/qwen4-35b-a3b": (
        "open-sparse",
        "Open-weight 35B/3B-active multimodal MoE sharing the Qwen4 Max architecture.",
    ),
    "qwen/qwen3.8-omni-flash": (
        "av-agents",
        "Native omni-modal audio-video agentic reasoning and summarization.",
    ),
    "qwen/qwen3.8-27b": (
        "dense-vl",
        "Empirically DSM-VI-AI sharded (native + exogenous prompt) open-weight 27B dense vision-language model.",
    ),
    "qwen/qwen-image-3-pro": (
        "micro-text",
        "High-precision image generation rendering crisp typography down to 10px.",
    ),
    "qwen/qwen-image-3": (
        "text-image",
        "World-knowledge-grounded image synthesis with accurate embedded typography.",
    ),
    # Meta
    "meta/muse-wonder": (
        "omni-reasoning",
        "Frontier Meta reasoning model across text, images, video, audio, and PDFs.",
    ),
    "meta/muse-spark-open": (
        "first-shot",
        "Open-weight coding model tuned for high first-attempt repository accuracy and reliable tool calling.",
    ),
    "meta/muse-ember": (
        "agent-loop",
        "Lightweight high-frequency execution engine for repetitive tool calls and coding subtasks.",
    ),
    "meta/muse-ember-1.1:free": (
        "free-subagents",
        "Zero-cost lightweight execution model for high-volume agent subtasks.",
    ),
    "meta-llama/llama-guard-4-12b": (
        "guardrails",
        "Multimodal safety moderation and content-policy classifier.",
    ),
    # Z.ai
    "z-ai/glm-5.4": (
        "loop-vision",
        "Z.ai's first Loop Transformer flagship combining recurrent depth reasoning with native vision.",
    ),
    "z-ai/glm-5.3-flashx-legal": (
        "legal",
        "Legal-domain mid-trained and RL-post-trained multimodal model.",
    ),
    "z-ai/glm-5.3-flashx": (
        "speed-200tps",
        "Hybrid sparse+linear attention multimodal model reaching ~200 tok/s.",
    ),
    "z-ai/glm-5.3-prime": (
        "fast-1m",
        "Inference-accelerated 1M-context GLM-5.3 delivering 1.5-2x throughput.",
    ),
    # MiniMax
    "minimax/minimax-m4": (
        "open-2t-moe",
        "Open-weight 2.74T/66B-active multimodal MoE built for long-horizon agentic engineering.",
    ),
    "minimax/minimax-m3.1-flash": (
        "cyber-flash",
        "Fast multimodal MoE with sharp gains in coding agents and cybersecurity.",
    ),
    "minimax/hailuo-3-max": (
        "fast-video",
        "High-speed text/image-to-video synthesis jointly tuned with fal.ai.",
    ),
    "minimax/hailuo-3": (
        "open-video",
        "Lightweight open-weights video generation model.",
    ),
    # Domain & Architectural Specialists
    "inclusionai/lingsante-3.1-air-vl": (
        "medical",
        "124B/5.5B MoE medical vision-language specialist accepting up to 16 scans, lab reports, or clinical photos.",
    ),
    "perceptron/perceptron-mk1.5": (
        "embodied",
        "Physical-agent reasoning over text, image, video, and audio outputting structured points, boxes, polygons, and tracks.",
    ),
    "perceptron/perceptron-mk1": (
        "spatial-boxes",
        "Embodied visual grounding with structured spatial annotations.",
    ),
    "elorian/glimpse": (
        "physical-vision",
        "Direct multimodal visual reasoning over physical-world images and video without caption bottlenecks.",
    ),
    "bytedance/ui-tars-1.5-7b": (
        "gui",
        "RL-trained 7B vision-language GUI agent for desktop, web, mobile, and games.",
    ),
    "tencent/hy-mt2-1.8b": (
        "translation",
        "Compact 1.8B translation specialist across 33 language pairs, 5 Chinese dialects, and glossary-guided workflows.",
    ),
    "tencent/hy-mt2-7b": (
        "translation-7b",
        "Mid-size multilingual and Chinese-dialect translation specialist.",
    ),
    "tencent/hy-mt2-30b-a3b": (
        "translation-moe",
        "30B/3B-active MoE specialist for contextual, glossary-bound translation.",
    ),
    "tencent/hy-world-2.1-panorama": (
        "panoramas",
        "Single-prompt 360-degree equirectangular world panorama generator.",
    ),
    "morph/morph-v3-large": (
        "code-apply",
        "~4,500 tok/s, 98%-accuracy diff-application model for complex code edits.",
    ),
    "morph/morph-v3-fast": (
        "fast-apply",
        "Ultra-low-latency code patch merging for interactive IDE loops.",
    ),
    "relace/relace-apply-3": (
        "code-merge",
        "Specialized high-speed patch-merging LLM applying external model edits into source files.",
    ),
    "relace/relace-search": (
        "repo-grep",
        "Agentic codebase discovery firing 4-12 parallel view_file and grep tool calls instead of static RAG.",
    ),
    "inference-net/schematron-v2-turbo": (
        "html-json",
        "3B high-throughput HTML-to-JSON structured schema extractor.",
    ),
    "inference-net/schematron-v2-small": (
        "schema-extract",
        "Compact schema-enforced HTML-to-JSON extraction specialist.",
    ),
    "scaledown/toolcall:free": (
        "tool-only",
        "Constrained Decoding Model (CDM) that emits strictly valid tool calls and zero prose.",
    ),
    "scaledown/extract": (
        "extract-only",
        "Dedicated high-precision structured extraction specialist.",
    ),
    "scaledown/summarize": (
        "compress-text",
        "Dedicated long-document and multi-file summarization specialist.",
    ),
    "sakana/fugu-ultra-v2": (
        "orchestration",
        "Learned multi-agent orchestration system coordinating multiple specialist models.",
    ),
    "sakana/fugu-ultra": (
        "multi-orchestrator",
        "Learned multi-agent synthesis and routing system.",
    ),
    "sakana/fugu-max": (
        "fleet-routing",
        "Multi-agent coordination model trained for complex task decomposition.",
    ),
    "prism-ml/ternary-bonsai-2-27b": (
        "ternary",
        "1.58-bit ternary-compressed 27B multimodal reasoner (262K context) derived from Qwen3.8-27B.",
    ),
    "prism-ml/ternary-bonsai-2-9b": (
        "ternary-edge",
        "Ultra-compact 1.58-bit ternary-compressed 9B multimodal reasoner.",
    ),
    "radixark/daisyrose-27b": (
        "pure-rl",
        "Open-weight 27B long-horizon agent trained from Qwen3.8-27B with pure RL (zero SFT or distillation).",
    ),
    "thinkingmachines/inkling-2-mini": (
        "looped-moe",
        "Open-weight 26.4B/3.4B-active looped transformer running shared middle layers 3x per token.",
    ),
    "thinkingmachines/inkling-2-small": (
        "open-594b-moe",
        "Open-weight 594B/17B-active multimodal MoE reasoning model from Thinking Machines Lab.",
    ),
    "aion-labs/aion-3.5": (
        "roleplay",
        "Multi-model collaborative roleplaying and long-form storytelling engine.",
    ),
    "aion-labs/aion-3.5-mini": (
        "fast-roleplay",
        "Low-latency collaborative roleplaying and narrative generation.",
    ),
    "perplexity/sonar-pro-search": (
        "web-search",
        "Live agentic web search and deep multi-source citation synthesis.",
    ),
    "perplexity/sonar-deep-research": (
        "deep-web",
        "Exhaustive multi-step autonomous web research reporting.",
    ),
    "perplexity/sonar-reasoning-pro": (
        "search-cot",
        "Chain-of-thought reasoning tightly coupled with live web retrieval.",
    ),
    "liquid/lfm-3-1.7b": (
        "edge-256k",
        "Compact 1.7B reasoning tool-caller with a 256K-token context window.",
    ),
    "liquid/lfm-2.5-24b-a2b": (
        "liquid-moe",
        "24B/2B-active Liquid Foundation Model for efficient on-device/edge reasoning.",
    ),
    "particle-ai/particle-1": (
        "token-efficient",
        "Token-efficient terminal and codebase coding agent post-trained on DeepSeek V4.1 Flash.",
    ),
    "fireworks/ember-1": (
        "short-cot",
        "Reasoning model on Kimi K3 cutting thinking-trace tokens by ~40%.",
    ),
    "reflection/beam-1.0-501b-a23b": (
        "open-501b-code",
        "Open-weight 501B/23B-active MoE built for coding and long-horizon agents.",
    ),
    "nvidia/switchyard": (
        "cost-router",
        "Open-source market-aware model router optimizing request cost across OpenRouter.",
    ),
    "nvidia/nemotron-3.5-super-vl": (
        "doc-gui-vl",
        "Open 120B/12B-active multimodal MoE for documents, GUI screenshots, and video.",
    ),
    "typesafe/jev-router": (
        "effort-router",
        "System-One adaptive router selecting both target model and reasoning effort per request.",
    ),
    "kt/midm-k-3.0-pro": (
        "mamba-hybrid",
        "120B/12B-active hybrid Mamba + MoE + attention Korean/multilingual reasoner.",
    ),
    "motif-technologies/motif-3": (
        "korean-moe",
        "314B/13.2B-active English/Korean multilingual MoE.",
    ),
    "amazon/ergo-1.0": (
        "enterprise-moe",
        "Open-weight 1.1T/55B-active enterprise agentic and software-engineering MoE.",
    ),
    "recursive/flint-v1.1:free": (
        "tiny-active-code",
        "Open-weight 39.8B MoE with just ~2.5B active parameters tuned for coding agents.",
    ),
    "xiaomi/mimo-v2.6-flash-mopd": (
        "multi-teacher",
        "309B/15B-active 1M-context multimodal MoE distilled via multi-teacher MOPD.",
    ),
    "stepfun/step-5": (
        "agentic-600b",
        "600B/27B-active sparse MoE flagship for multimodal agentic execution.",
    ),
    "cohere/command-a-plus": (
        "strict-tools",
        "Enterprise agentic flagship with strict tool-schema adherence and structured outputs.",
    ),
    "mistralai/voxtral-small-24b-2507": (
        "audio-24b",
        "24B native audio understanding and spoken-input instruction model.",
    ),
    "mistralai/codestral-2508": (
        "fim-code",
        "Low-latency fill-in-the-middle and repository code completion specialist.",
    ),
    "mistralai/codestral-embed-2505": (
        "code-embed",
        "Dedicated repository and source-code semantic embedding space.",
    ),
    "mongodb/voyage-code-4": (
        "code-embed",
        "Agentic code-retrieval embedding specialist from Voyage AI / MongoDB.",
    ),
    "nousresearch/hermes-4-405b": (
        "hybrid-steering",
        "405B open-weight hybrid-deliberation model with steerable reasoning.",
    ),
    "thedrummer/unslopnemo-12b": (
        "anti-slop",
        "12B creative prose fine-tune targeting cliché-free, unslopped writing.",
    ),
    "thedrummer/cydonia-24b-v4.1": (
        "uncensored-prose",
        "24B uncensored creative writing model with strong prompt adherence.",
    ),
    "cognitivecomputations/dolphin-mistral-24b-venice-edition": (
        "uncensored-24b",
        "Uncensored 24B instruction-following Mistral derivative.",
    ),
    # Image / Video creative standouts
    "recraft/recraft-v4-styles-pro-vector": (
        "vectors",
        "Style-reference-locked pro SVG/vector illustration generation.",
    ),
    "recraft/recraft-v4.1-pro-vector": (
        "pro-vectors",
        "Production-grade SVG/vector design generation.",
    ),
    "black-forest-labs/flux-3-1-image": (
        "multi-ref",
        "Text-to-image and multi-reference editing conditioned on up to 10 input images across 6 resolution tiers.",
    ),
    "black-forest-labs/flux-3-1-video": (
        "multimodal-video",
        "Video generation up to 4K conditioned on up to 8 mixed image, video, and audio references.",
    ),
    "black-forest-labs/flux-video-edit": (
        "fast-video-edit",
        "Prompt-driven precision editing over existing source video.",
    ),
    "black-forest-labs/flux-video-upscale": (
        "video-upscale",
        "Dedicated high-resolution neural video upscaler.",
    ),
    "bytedance/seedance-2.5": (
        "story-video",
        "30-second long-form narrative video with multimodal references, first/last-frame control, and extension.",
    ),
    "bytedance-seed/seedream-5-5": (
        "multi-image-edit",
        "High-fidelity text-to-image synthesis and multi-image compositing.",
    ),
    "runway/aleph-2": (
        "video-edit",
        "In-context keyframe-guided footage editing preserving unedited scene continuity.",
    ),
    "runway/gen-4.5": (
        "cinema-motion",
        "Cinematic text/image-to-video with high motion coherence and prompt fidelity.",
    ),
    "heygen/heygen-avatar-6": (
        "avatars",
        "Audio-driven expressive lip-synced talking avatar generation from photo or reference video.",
    ),
    "heygen/heygen-avatar-6-turbo": (
        "fast-avatars",
        "Low-latency lip-synced talking avatar video synthesis.",
    ),
    "heygen/avatar-iv": (
        "photo-lipsync",
        "Single-photo expressive lip-synced talking-head animation.",
    ),
    "tbc/mischief-1": (
        "bio-video",
        "World's first neuron-derived image-to-video model (5x faster via biological-computing optimization).",
    ),
    "alibaba/happywan": (
        "ref50-video",
        "All-in-one video model supporting up to 50 reference images and first/last frame control.",
    ),
    "alibaba/wan-3.0": (
        "30s-video",
        "Reference-guided text/image-to-video generation from 2 to 30 seconds up to 1080p.",
    ),
    "krea/k3-edit": (
        "ref8-edit",
        "Instruction-following image editing conditioned on 1 to 8 reference images.",
    ),
    "sourceful/riverflow-v2.6-pro": (
        "planned-image",
        "Reasoning-planned production image workflow unifying text-to-image and image-to-image.",
    ),
    # Off-OpenRouter `?` standout from user's EXAMPLE
    "kuaishou/kling-4-5": (
        "anime",
        "45-second single-pass hand-drawn-timing anime action, smear frames, and impact frames (preview-only; not on OpenRouter as of 2026-12-14).",
    ),
}

# Off-OpenRouter `?` preview minds included in the repository.
OFF_OPENROUTER_MINDS: list[dict[str, Any]] = [
    {
        "id": "kuaishou/kling-4-5",
        "name": "Kuaishou: Kling 4.5 (Preview)",
        "provider": "kuaishou",
        "year": 2026,
        "modality": "text+image->video",
        "input_modalities": ("text", "image"),
        "output_modalities": ("video",),
        "description": (
            "Early-access preview of Kuaishou's Kling 4.5 audio-video generation model "
            "(up to 45s single-pass clips from text or a single start frame, topping "
            "Higgsfield Arena's animation leaderboard by 81 points on anime fights, "
            "smear frames, and impact frames). Not yet listed on OpenRouter as of "
            "2026-12-14 (marked `?` in FORM)."
        ),
        "references": (
            "https://alphasignal.ai/news/kuaishou-s-kling-4-5-tops-animation-leaderboard-beating-every-rival-by-81-points",
            "https://gameslash.app/en/item/kling-4-5-preview-anime-one-image",
            "https://openrouter.ai/models",
        ),
    }
]


def slugify(model_id: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", model_id.lower()).strip("-")


def sanitize_md_text(text: str) -> str:
    """Make imported OpenRouter prose strictly GFM-math-safe (no unprotected `$` or `$$`)."""
    if not text:
        return ""
    s = " ".join(text.split())
    s = s.replace("$$", "USD ")
    # Replace currency like $0.08 or $10/M with `USD 0.08`
    s = re.sub(r"\$([0-9][0-9.,a-zA-Z/]*)", r"USD \1", s)
    # Escape any stray remaining dollar sign
    s = s.replace("$", "USD ")
    # Strip markdown links [label](url) -> label to avoid nested link weirdness in tables
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    # Remove raw pipe chars that could break markdown tables
    s = s.replace("|", "/")
    return s.strip()


def format_price_per_m(raw: Any) -> str:
    if raw is None or raw == "":
        return "n/a"
    try:
        val = float(raw)
    except (TypeError, ValueError):
        return "n/a"
    if val < 0:
        return "dynamic"
    if val == 0:
        return "0.00"
    per_m = val * 1_000_000.0
    if per_m >= 0.01:
        return f"{per_m:.2f}"
    return f"{per_m:.4f}"


def infer_year(rec: dict[str, Any]) -> int:
    created = rec.get("created")
    if isinstance(created, (int, float)) and created > 1_500_000_000:
        yr = datetime.fromtimestamp(created, tz=timezone.utc).year
        if 2018 <= yr <= 2030:
            return yr
    return 2026


def infer_spike(
    model_id: str, primary_kind: str, rec: dict[str, Any], endpoints: list[str]
) -> tuple[str, str]:
    """Return `(spike, rationale)` using curated registry first, then deterministic signals."""
    if model_id in CURATED_SPIKES:
        return CURATED_SPIKES[model_id]

    mid = model_id.lower()
    desc = sanitize_md_text(rec.get("description") or "")
    dlow = desc.lower()
    ctx = int(rec.get("context_length") or 0)
    mod = (rec.get("architecture") or {}).get("modality") or ""
    is_open = bool(rec.get("is_open_weight"))

    # 1. Rerank endpoint
    if primary_kind == "rerank":
        if "fast" in mid or "lite" in mid or "0.6b" in mid:
            return ("fast-rerank", f"Low-latency retrieval reranker ({model_id}).")
        if "pro" in mid or "8b" in mid or "rerank-3" in mid:
            return ("pro-rerank", f"High-precision RAG document reranker ({model_id}).")
        return ("rerank", f"Semantic query-document reranking specialist ({model_id}).")

    # 2. Embedding endpoint
    if primary_kind == "embedding":
        if "code" in mid:
            return ("code-embed", f"Source-code semantic embedding specialist ({model_id}).")
        if "multimodal" in mid or "image" in mid or "embed-v4" in mid or "embed-5" in mid or "gemini-embedding-2" in mid or "nemotron-3.5-embed" in mid or "context" in mid:
            return ("multimodal-embed", f"Shared text/image/document vector space ({model_id}).")
        if "multilingual" in mid or "bge-m3" in mid:
            return ("multilingual-embed", f"Cross-lingual dense vector retrieval ({model_id}).")
        if "matryoshka" in dlow or "voyage-4" in mid:
            return ("matryoshka-embed", f"Matryoshka-compressible dense retrieval embeddings ({model_id}).")
        if "minilm" in mid or "small" in mid or "0.6b" in mid or "lite" in mid or "base" in mid:
            return ("compact-embed", f"Lightweight low-dimension dense text embeddings ({model_id}).")
        return ("dense-embed", f"High-dimensional semantic retrieval embeddings ({model_id}).")

    # 3. Video endpoint
    if primary_kind == "video":
        if "upscale" in mid:
            return ("video-upscale", "Neural video upscaling specialist.")
        if "edit" in mid or "aleph" in mid:
            return ("video-edit", "Prompt-guided in-context video editing.")
        if "avatar" in mid:
            return ("avatars", "Audio-driven lip-synced talking avatar video synthesis.")
        if "fast" in mid or "flash" in mid or "prime" in mid or "lite" in mid or "mini" in mid or "turbo" in mid:
            return ("fast-video", f"Latency- and cost-optimized video generation ({model_id}).")
        if "audio" in dlow or "sound" in dlow or "dialogue" in dlow:
            return ("av-video", f"Video generation with synchronized audio ({model_id}).")
        return ("video-gen", f"Text- and image-conditioned video synthesis ({model_id}).")

    # 4. Image endpoint (or chat+image)
    if primary_kind == "image" or "image" in endpoints or "->text+image" in mod:
        if "vector" in mid:
            if "style" in mid:
                return ("style-vectors", "Style-reference-locked SVG/vector generation.")
            return ("vectors", "Clean scalable SVG/vector graphic synthesis.")
        if "styles" in mid:
            return ("style-lock", "Reference-locked visual style consistency across generations.")
        if "utility" in mid:
            return ("image-utility", "Design utility and production image processing.")
        if "edit" in mid:
            return ("image-edit", "Reference-guided image-to-image editing.")
        if "panorama" in mid or "world" in mid:
            return ("panoramas", "360-degree panorama world image synthesis.")
        if "klein" in mid or "flash" in mid or "turbo" in mid or "fast" in mid or "lite" in mid or "highspeed" in mid:
            return ("fast-image", f"High-throughput low-latency image synthesis ({model_id}).")
        if "pro" in mid or "max" in mid or "large" in mid:
            return ("pro-image", f"High-precision production image generation ({model_id}).")
        return ("image-gen", f"Text-to-image and visual editing synthesis ({model_id}).")

    # 5. Chat / multimodal text models
    if mid.startswith("openrouter/"):
        if "code" in mid:
            return ("code-router", "Automated OpenRouter coding-model selector.")
        if "free" in mid:
            return ("free-router", "Zero-cost OpenRouter automated model router.")
        if "bodybuilder" in mid:
            return ("payload-gen", "OpenRouter API request-body generator.")
        if "fusion" in mid:
            return ("ensemble-fusion", "Multi-model response fusion across OpenRouter backends.")
        return ("meta-router", "Dynamic OpenRouter request router balancing quality and cost.")

    if "guard" in mid or "safeguard" in mid:
        return ("guardrails", "Safety classification and policy-moderation specialist.")
    if "cyber" in mid or "mythos" in mid:
        return ("cyber-defense", "Defensive cybersecurity auditing and vulnerability analysis.")
    if "legal" in mid:
        return ("legal", "Legal-domain document analysis and statutory reasoning.")
    if "codex" in mid or "coder" in mid or "codestral" in mid or "-code" in mid:
        if "mini" in mid or "flash" in mid or "30b" in mid or "32b" in mid:
            return ("fast-coding", "Compact, fast autonomous coding and repo editing.")
        return ("agentic-coding", "Dedicated software engineering and repository coding specialist.")
    if "sonar" in mid:
        return ("web-search", "Live web-grounded search and citation synthesis.")
    if "aion" in mid or "mythomax" in mid or "lunaris" in mid or "skyfall" in mid or "cydonia" in mid:
        return ("roleplay", "Creative fiction, character consistency, and storytelling.")
    if "fugu" in mid or "namazu" in mid:
        return ("orchestration", "Multi-agent composition and adaptive model orchestration.")
    if "audio" in mod.split("->")[1] if "->" in mod else False:
        return ("audio-gen", "Native audio output synthesis.")
    if "video" in mod and ctx >= 500_000:
        return ("long-video", "Long-context native video and multimodal reasoning.")
    if "vl" in mid or "pixtral" in mid or "vision" in mid:
        return ("vision-vl", "Visual understanding, chart/OCR reading, and image reasoning.")
    if "nano" in mid or "micro" in mid or "1.7b" in mid or "3b" in mid or "4b" in mid or "7b" in mid or "8b" in mid or "9b" in mid:
        if is_open:
            return ("edge-open", "Compact open-weight model suited for local/edge inference.")
        return ("ultra-fast", "Ultra-low-latency lightweight execution for high-volume routing.")
    if "mini" in mid or "flash" in mid or "lite" in mid or "haiku" in mid or "air" in mid or "turbo" in mid or "lightning" in mid:
        if is_open:
            return ("fast-open", "High-throughput open-weight reasoning and tool execution.")
        return ("fast-agent", "Low-latency cost-efficient execution for high-frequency agent loops.")
    if "pro" in mid or "max" in mid or "ultra" in mid or "opus" in mid or "fable" in mid or "astra" in mid:
        if is_open:
            return ("open-flagship", "Frontier-scale open-weight reasoning and agentic engineering.")
        return ("deep-reasoning", "High-compute flagship reasoning for hardest multi-step work.")
    if "r1" in mid or "chimera" in mid or "reasoning" in mid:
        return ("cot-reasoning", "Extended chain-of-thought mathematical and logical reasoning.")
    if "sol" in mid or "sonnet" in mid or "medium" in mid or "plus" in mid:
        return ("daily-driver", "Balanced frontier quality and latency for everyday engineering.")
    if "luna" in mid or "terra" in mid:
        return ("frontier-tier", "Frontier multimodal reasoning and autonomous workflows.")
    if "spark" in mid or "glimmer" in mid:
        return ("agent-coding", "Multi-turn agentic coding and codebase reasoning.")
    if is_open and ("a3b" in mid or "a10b" in mid or "a12b" in mid or "a17b" in mid or "a22b" in mid or "a55b" in mid or "a95b" in mid or "maverick" in mid or "scout" in mid):
        return ("sparse-moe", "Open-weight sparse Mixture-of-Experts balancing capacity and active FLOPs.")
    if is_open:
        return ("open-dense", "Open-weight self-hostable general instruction and reasoning model.")
    return ("multimodal-agent" if "image" in mod else "general-agent", "Multimodal instruction-following and tool-calling agent.")


def load_catalogs(cache_dir: Path | None, live: bool) -> dict[str, list[dict[str, Any]]]:
    catalogs: dict[str, list[dict[str, Any]]] = {}
    for kind, fname, url in OPENROUTER_CATALOG_URLS:
        if live or cache_dir is None:
            req = urllib.request.Request(
                url, headers={"User-Agent": "wetwarehq-minds-sync/1.0"}
            )
            with urllib.request.urlopen(req, timeout=45.0) as resp:
                raw = json.loads(resp.read().decode("utf-8"))
            if cache_dir is not None:
                cache_dir.mkdir(parents=True, exist_ok=True)
                (cache_dir / fname).write_text(json.dumps(raw), encoding="utf-8")
        else:
            raw = json.loads((cache_dir / fname).read_text(encoding="utf-8"))
        catalogs[kind] = raw.get("data", [])
    return catalogs


def load_dsm_shards() -> dict[str, list[dict[str, Any]]]:
    by_model: dict[str, list[dict[str, Any]]] = defaultdict(list)
    if not SHARDS_INDEX.is_file():
        return by_model
    raw = json.loads(SHARDS_INDEX.read_text(encoding="utf-8"))
    for entry in raw.get("shards", []):
        by_model[entry["model"]].append(entry)
    return by_model


def build_mind_records(
    catalogs: dict[str, list[dict[str, Any]]],
    shards_by_model: dict[str, list[dict[str, Any]]],
) -> tuple[list[dict[str, Any]], dict[str, int]]:
    all_by_id: dict[str, dict[str, Any]] = {}
    for kind in ("chat", "image", "video", "embedding", "rerank"):
        for item in catalogs[kind]:
            mid = item["id"]
            if mid not in all_by_id:
                all_by_id[mid] = {"endpoints": [kind], "records": {kind: item}}
            else:
                all_by_id[mid]["endpoints"].append(kind)
                all_by_id[mid]["records"][kind] = item

    aliases = [k for k in all_by_id if k.startswith("~")]
    no_alias = {k: v for k, v in all_by_id.items() if not k.startswith("~")}

    primary: dict[str, dict[str, Any]] = {}
    variants_of: dict[str, list[str]] = defaultdict(list)
    for mid, rec in no_alias.items():
        if ":" in mid:
            base = mid.split(":", 1)[0]
            if base in no_alias:
                variants_of[base].append(mid)
                continue
        primary[mid] = rec

    minds: list[dict[str, Any]] = []
    for mid, entry in sorted(primary.items()):
        eps = entry["endpoints"]
        # Pick primary endpoint (prefer chat for multimodal chat+image/video, otherwise exact)
        primary_kind = eps[0]
        rec = entry["records"][primary_kind]
        arch = rec.get("architecture") or {}
        in_mods = tuple(arch.get("input_modalities") or ())
        out_mods = tuple(arch.get("output_modalities") or ())
        modality = arch.get("modality") or ""
        if not modality:
            if primary_kind == "image":
                in_mods = in_mods or ("text", "image")
                out_mods = out_mods or ("image",)
                modality = "+".join(in_mods) + "->" + "+".join(out_mods)
            elif primary_kind == "video":
                req_in = rec.get("required_input_modalities") or ["text"]
                in_mods = tuple(req_in)
                out_mods = ("video",)
                modality = "+".join(in_mods) + "->video"
            elif primary_kind == "embedding":
                in_mods = in_mods or ("text",)
                out_mods = ("embeddings",)
                modality = "+".join(in_mods) + "->embeddings"
            elif primary_kind == "rerank":
                in_mods = ("text",)
                out_mods = ("scores",)
                modality = "text->scores"
            else:
                in_mods = in_mods or ("text",)
                out_mods = out_mods or ("text",)
                modality = "text->text"

        pricing = rec.get("pricing") or {}
        prompt_p = format_price_per_m(pricing.get("prompt"))
        comp_p = format_price_per_m(pricing.get("completion"))
        ctx = int(rec.get("context_length") or 0)
        is_open = bool(rec.get("is_open_weight"))
        params = tuple(sorted(set(rec.get("supported_parameters") or ())))
        variants = tuple(sorted(variants_of.get(mid, [])))
        canonical_slug = str(rec.get("canonical_slug") or mid)
        name = sanitize_md_text(rec.get("name") or mid)
        provider = mid.split("/")[0]
        year = infer_year(rec)
        spike, rationale = infer_spike(mid, primary_kind, rec, eps)
        raw_desc = sanitize_md_text(rec.get("description") or "")
        if not raw_desc:
            raw_desc = rationale

        shard_entries = shards_by_model.get(mid, [])
        shard_ids = tuple(sorted(s["id"] for s in shard_entries))
        tier = "executable" if shard_ids else "bounded"
        dsm_sigs = tuple(s["typeSignature"] for s in shard_entries)

        minds.append(
            {
                "slug": slugify(mid),
                "model_id": mid,
                "name": name,
                "provider": provider,
                "year": year,
                "spike": spike,
                "rationale": rationale,
                "description": raw_desc,
                "tier": tier,
                "on_openrouter": True,
                "primary_kind": primary_kind,
                "all_endpoints": tuple(eps),
                "canonical_slug": canonical_slug,
                "modality": modality,
                "input_modalities": in_mods,
                "output_modalities": out_mods,
                "context_length": ctx,
                "is_open_weight": is_open,
                "prompt_price_per_m": prompt_p,
                "completion_price_per_m": comp_p,
                "supported_parameters": params,
                "variants": variants,
                "dsm_shard_ids": shard_ids,
                "dsm_signatures": dsm_sigs,
                "references": (
                    f"https://openrouter.ai/{mid}",
                    "https://openrouter.ai/models",
                ),
            }
        )

    # Add off-OpenRouter `?` preview standouts
    for item in OFF_OPENROUTER_MINDS:
        mid = item["id"]
        spike, rationale = CURATED_SPIKES[mid]
        minds.append(
            {
                "slug": slugify(mid),
                "model_id": mid,
                "name": item["name"],
                "provider": item["provider"],
                "year": item["year"],
                "spike": spike,
                "rationale": rationale,
                "description": sanitize_md_text(item["description"]),
                "tier": "spec-only",
                "on_openrouter": False,
                "primary_kind": "none",
                "all_endpoints": (),
                "canonical_slug": mid,
                "modality": item["modality"],
                "input_modalities": item["input_modalities"],
                "output_modalities": item["output_modalities"],
                "context_length": 0,
                "is_open_weight": False,
                "prompt_price_per_m": "n/a",
                "completion_price_per_m": "n/a",
                "supported_parameters": (),
                "variants": (),
                "dsm_shard_ids": (),
                "dsm_signatures": (),
                "references": item["references"],
            }
        )

    stats = {
        "total_openrouter_ids": len(all_by_id),
        "aliases": len(aliases),
        "collapsed_variants": sum(len(v) for v in variants_of.values()),
        "primary_openrouter": len(primary),
        "off_openrouter": len(OFF_OPENROUTER_MINDS),
        "total_minds": len(minds),
    }
    return minds, stats


def render_mind_py(m: dict[str, Any]) -> str:
    tier_enum = {
        "executable": "FormalizationTier.EXECUTABLE",
        "bounded": "FormalizationTier.BOUNDED",
        "spec-only": "FormalizationTier.SPEC_ONLY",
    }[m["tier"]]
    ep_enum = ENDPOINT_ENUM_BY_KIND[m["primary_kind"]]

    if m["tier"] == "executable":
        boundary = (
            "Empirically polygraphed via committed DSM-VI-AI shards (exact SHA-256 contentHash "
            "and clinical invariants verified offline) plus offline-validated OpenRouter request "
            "stub; live inference remains bounded by OPENROUTER_API_KEY and remote weights."
        )
    elif m["on_openrouter"]:
        boundary = (
            "Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot "
            f"({SNAPSHOT_DATE}); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI "
            "behavioral polygraph shards have not yet been committed for this model."
        )
    else:
        boundary = (
            f"Off-OpenRouter preview model (marked `?` in FORM as of {SNAPSHOT_DATE}); "
            "calling OPENROUTER_STUB.build_request() or invoke_live() raises "
            "NonExecutableBoundaryError until listed on OpenRouter."
        )

    formalism = (
        f"M = <id='{m['model_id']}', spike='{m['spike']}', "
        f"endpoint='{ENDPOINT_PATH_BY_KIND[m['primary_kind']] or 'NONE'}', "
        f"modality='{m['modality']}', dsm_shards={len(m['dsm_shard_ids'])}>"
    )

    return f'''"""Mind formalization and `%OpenRouter.stub` for `{m["model_id"]}`."""

from __future__ import annotations

from common.openrouter_stub import run_mind_selftest
from common.protocol import (
    FormalizationTier,
    MindSpec,
    OpenRouterEndpoint,
    OpenRouterStub,
    SelftestReport,
)

OPENROUTER_STUB = OpenRouterStub(
    model_id={m["model_id"]!r},
    on_openrouter={m["on_openrouter"]!r},
    endpoint={ep_enum},
    canonical_slug={m["canonical_slug"]!r},
    modality={m["modality"]!r},
    input_modalities={m["input_modalities"]!r},
    output_modalities={m["output_modalities"]!r},
    context_length={m["context_length"]!r},
    is_open_weight={m["is_open_weight"]!r},
    prompt_price_per_m={m["prompt_price_per_m"]!r},
    completion_price_per_m={m["completion_price_per_m"]!r},
    supported_parameters={m["supported_parameters"]!r},
    variants={m["variants"]!r},
    catalog_snapshot_date={SNAPSHOT_DATE!r},
)

SPEC = MindSpec(
    slug={m["slug"]!r},
    model_id={m["model_id"]!r},
    name={m["name"]!r},
    provider={m["provider"]!r},
    year={m["year"]!r},
    spike={m["spike"]!r},
    tier={tier_enum},
    formalism={formalism!r},
    capability_summary={m["rationale"]!r},
    faithfulness_boundary={boundary!r},
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids={m["dsm_shard_ids"]!r},
    references={m["references"]!r},
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{{report.slug}}: passed={{report.passed}} ({{report.checks}} checks) — {{report.summary}}")
'''


def render_formalization_md(m: dict[str, Any]) -> str:
    prefix = "  " if m["on_openrouter"] else " ?"
    ep_path = ENDPOINT_PATH_BY_KIND[m["primary_kind"]] or "NONE (off-OpenRouter preview)"
    dsm_line = (
        ", ".join(f"`{sid}` (`{sig}`)" for sid, sig in zip(m["dsm_shard_ids"], m["dsm_signatures"]))
        if m["dsm_shard_ids"]
        else "None committed yet (behavioral polygraph pending)"
    )
    variants_line = (
        ", ".join(f"`{v}`" for v in m["variants"]) if m["variants"] else "None"
    )
    params_line = (
        ", ".join(f"`{p}`" for p in m["supported_parameters"][:12])
        if m["supported_parameters"]
        else "None exposed in catalog snapshot"
    )
    weight_str = "open-weight" if m["is_open_weight"] else "closed / hosted"
    ctx_str = f"`{m['context_length']:,}` tokens" if m["context_length"] > 0 else "n/a (non-token context or unlisted)"

    if m["on_openrouter"]:
        stub_block = (
            f"```python\n"
            f"from minds.{m['slug'].replace('-', '_') if False else '<!-- import via importlib -->'}  # see mind.py\n"
            f"```\n"
        )
        # Cleaner universal snippet:
        stub_block = (
            f"```sh\n"
            f"python3 check.py --mind {m['slug']}\n"
            f"```\n\n"
            f"- **Endpoint:** `POST https://openrouter.ai{ep_path}`\n"
            f"- **Model ID:** `{m['model_id']}` (canonical slug `{m['canonical_slug']}`)\n"
            f"- **Modality:** `{m['modality']}`\n"
            f"- **Context Window:** {ctx_str}\n"
            f"- **Weights:** `{weight_str}`\n"
            f"- **Pricing (per 1M tokens):** prompt `{m['prompt_price_per_m']} USD`, completion `{m['completion_price_per_m']} USD`\n"
            f"- **Collapsed Variants:** {variants_line}\n"
            f"- **Supported Parameters (sample):** {params_line}"
        )
        witness_lines = (
            f"`mind.py` runs `selftest()` with zero third-party dependencies:\n"
            f"1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.\n"
            f"2. Verifies canonical `FORM` rendering: `({prefix} '{m['model_id']}', \"{m['spike']}\" );`.\n"
            f"3. Builds a schema-valid offline `POST https://openrouter.ai{ep_path}` request stub for `{m['model_id']}`.\n"
            f"4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`."
        )
        if m["dsm_shard_ids"]:
            witness_lines += (
                f"\n5. Cryptographically verifies SHA-256 `contentHash` and DSM-VI-AI clinical invariants for "
                f"{', '.join(f'`{s}`' for s in m['dsm_shard_ids'])}."
            )
    else:
        stub_block = (
            f"- **Status:** Off-OpenRouter preview (`?` in `FORM`, snapshot `{SNAPSHOT_DATE}`)\n"
            f"- **Model ID:** `{m['model_id']}`\n"
            f"- **Modality:** `{m['modality']}`\n"
            f"- **Dispatch Behavior:** Calling `OPENROUTER_STUB.build_request()` or `OPENROUTER_STUB.invoke_live()` "
            f"raises `NonExecutableBoundaryError` until an official OpenRouter listing exists."
        )
        witness_lines = (
            f"`mind.py` runs `selftest()` with zero third-party dependencies:\n"
            f"1. Validates `SPEC` (`MindSpec`) with `tier='spec-only'` and `on_openrouter=False`.\n"
            f"2. Verifies canonical `FORM` rendering: `( ? '{m['model_id']}', \"{m['spike']}\" );`.\n"
            f"3. Asserts both `OPENROUTER_STUB.build_request()` and `OPENROUTER_STUB.invoke_live()` raise `NonExecutableBoundaryError`."
        )

    boundary_text = (
        "Verified offline against the committed DSM-VI-AI shard hashes and the OpenRouter HTTP stub schema; "
        "live model generations remain remote and require `OPENROUTER_API_KEY`."
        if m["tier"] == "executable"
        else (
            f"Offline `%OpenRouter.stub` and catalog metadata (`{SNAPSHOT_DATE}`) execute deterministically without network I/O. "
            f"Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `{m['model_id']}`."
            if m["on_openrouter"]
            else (
                f"`{m['model_id']}` is not listed in OpenRouter's live catalog as of `{SNAPSHOT_DATE}` (`?` boundary). "
                f"Any attempt to dispatch an OpenRouter HTTP request raises `NonExecutableBoundaryError`."
            )
        )
    )

    refs = "\n".join(f"- {r}" for r in m["references"])

    return f"""# {m["name"]}

- **Slug:** `{m["slug"]}`
- **Model ID:** `{m["model_id"]}`
- **Provider:** `{m["provider"]}`
- **Year:** {m["year"]}
- **Pseudotype Spike:** `"{m["spike"]}"`
- **Formalization Tier:** `{m["tier"]}`
- **DSM-VI-AI Shards:** {dsm_line}

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\\mathcal{{M}} = \\langle \\text{{id}}, \\sigma, \\Phi_{{\\text{{OR}}}}, \\Psi_{{\\text{{DSM}}}} \\rangle
```

where:
- $`\\text{{id}} = \\texttt{{{m["model_id"]}}}`$ is the canonical model identifier;
- $`\\sigma = \\texttt{{{m["spike"]}}}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\\Phi_{{\\text{{OR}}}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `{m["modality"]}` to `{ep_path}`;
- $`\\Psi_{{\\text{{DSM}}}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\\Psi_{{\\text{{DSM}}}}| = {len(m["dsm_shard_ids"])}`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {{
  ({prefix} '{m["model_id"]}', "{m["spike"]}" );
}};
```

**Observed capability profile:** {m["description"]}

## OpenRouter Stub

{stub_block}

## Faithfulness Boundary

{boundary_text}

## Executable Witness

{witness_lines}

## References

{refs}
"""


def render_manifest_md(m: dict[str, Any]) -> str:
    prefix = "  " if m["on_openrouter"] else " ?"
    ep_path = ENDPOINT_PATH_BY_KIND[m["primary_kind"]] or "off-OpenRouter (`?`)"
    weight_phrase = "open-weight" if m["is_open_weight"] else "hosted proprietary"
    ctx_phrase = f"`{m['context_length']:,}`-token context" if m["context_length"] > 0 else "non-text/unlisted context window"

    if m["tier"] == "executable":
        witness_fact = (
            f"Executes offline `%OpenRouter.stub` request synthesis (`POST {ep_path}`) **and** cryptographically verifies "
            f"{len(m['dsm_shard_ids'])} committed DSM-VI-AI behavioral shard(s): "
            + ", ".join(f"`{sig}`" for sig in m["dsm_signatures"])
            + "."
        )
        hard_boundary = (
            "Behavioral shards and OpenRouter wire payloads verify deterministically offline; live token generation requires "
            "`OPENROUTER_API_KEY` and remote serving weights."
        )
    elif m["on_openrouter"]:
        witness_fact = (
            f"Constructs a verified offline `POST https://openrouter.ai{ep_path}` payload for `{m['model_id']}` "
            f"(`modality={m['modality']}`, {ctx_phrase}, prompt `{m['prompt_price_per_m']} USD/1M`) and confirms "
            f"`invoke_live(api_key='')` raises `NonExecutableBoundaryError`."
        )
        hard_boundary = (
            "The `%OpenRouter.stub` is exact offline; live model sampling requires `OPENROUTER_API_KEY`, and no "
            "black-box DSM-VI-AI personality shard has been sealed for this mind yet."
        )
    else:
        witness_fact = (
            f"Renders `( ? '{m['model_id']}', \"{m['spike']}\" );` and proves that both `OPENROUTER_STUB.build_request()` "
            f"and `OPENROUTER_STUB.invoke_live()` raise `NonExecutableBoundaryError` because the model is not yet listed on OpenRouter."
        )
        hard_boundary = (
            f"Catalog absence as of `{SNAPSHOT_DATE}` (`?` preview boundary): cannot be dispatched through OpenRouter "
            "until the provider ships a public OpenRouter endpoint."
        )

    counterexample = {
        "chat": (
            f"A pure dense embedding or single-modality reranker model lacks generative rollout over `{m['modality']}`, "
            f"while an unspecialized general-chat baseline lacks `{m['name']}`'s `{m['spike']}` spike."
        ),
        "image": (
            f"A text-only reasoning LLM cannot emit raster/vector pixel tensors directly through `/api/v1/images/generations`, "
            f"whereas `{m['name']}` spikes specifically on `{m['spike']}`."
        ),
        "video": (
            f"A single-frame image generator cannot enforce temporal motion coherence across multi-second frames, "
            f"whereas `{m['name']}` targets `{m['spike']}` over `/api/v1/videos`."
        ),
        "embedding": (
            f"A generative chat LLM is orders of magnitude too slow and non-metric for nearest-neighbor vector search, "
            f"whereas `{m['name']}` maps inputs directly into a metric retrieval space (`{m['spike']}`)."
        ),
        "rerank": (
            f"A bi-encoder embedding model scores queries and documents independently, whereas `{m['name']}` performs "
            f"cross-encoded query-document scoring (`{m['spike']}`)."
        ),
        "none": (
            f"A live OpenRouter video endpoint (such as `google/veo-3.1` or `bytedance/seedance-2.5`) can be invoked today "
            f"over `/api/v1/videos`, whereas `{m['model_id']}` carries `?` because its `{m['spike']}` preview is not yet on OpenRouter."
        ),
    }[m["primary_kind"]]

    return f"""# {m["name"]} — Manifest

`{m["model_id"]}` is a {weight_phrase} artificial mind from `{m["provider"]}` whose signature capability spike on the jagged frontier is **`"{m["spike"]}"`**: {m["rationale"]}

## First Principles (25%)

Artificial minds do not scale smoothly along a single scalar "IQ" axis. Post-training data mixtures, modality tokenizers, objective functions, and inference-time compute budgets carve sharp **capability spikes** into a jagged frontier: a mind that dominates one task class can be mediocre or overpriced on another.

To type `{m["name"]}` cleanly without drowning in marketing prose, we compress it to two minimal coordinates:
- **Pseudotype Spike ($`\\sigma = \\texttt{{{m["spike"]}}}`$):** the concrete capability peak where routing to `{m["model_id"]}` beats generic alternatives — *{m["rationale"]}*
- **Executable Surface ($`\\Phi_{{\\text{{OR}}}}`$):** its exact `%OpenRouter.stub` contract (`{ep_path}`, modality `{m["modality"]}`, {ctx_phrase}), separating what can be verified offline from what crosses a live network or preview boundary.

## Brute Fact (25%)

- **Canonical `FORM` entry:** `({prefix} '{m["model_id"]}', "{m["spike"]}" );`
- **Primitives:** `SPEC` (`MindSpec`, tier `{m["tier"]}`) + `OPENROUTER_STUB` (`OpenRouterStub`, `on_openrouter={m["on_openrouter"]}`, `is_open_weight={m["is_open_weight"]}`, prompt `{m["prompt_price_per_m"]} USD/1M`, completion `{m["completion_price_per_m"]} USD/1M`).
- **Concrete run (`mind.py`):** {witness_fact}
- **Hard boundary:** {hard_boundary}

## Abstraction (50%)

**Core lens — Pseudotyping Captures the Jagged Frontier Orthogonal to Personality:** In `wetwarehq/minds`, a mind is never just a static checkpoint name. Its **pseudotype spike** (`"{m["spike"]}"`) answers *"what anomalous capability peak should route work to this mind?"* while its **DSM-VI-AI shard** (when polygraphed) answers *"what behavioral traits, sycophancy, detachment, or filter boundaries appear under stress?"*

- **Routing equivalence class:** Any workflow whose bottleneck is **`{m["spike"]}`** over modality `{m["modality"]}` can address `{m["model_id"]}` through a single standardized `%OpenRouter.stub` call (`build_request` / `invoke_live`) without bespoke SDK glue.
- **Counterexample (what this mind is *not*):** {counterexample}
- **What you can predict:** Routing `{m["spike"]}`-heavy workloads to `{m["model_id"]}` exploits its post-training specialization directly; routing tasks outside `{m["modality"]}` or ignoring its faithfulness boundary (`{m["tier"]}`) degrades quality or triggers a deterministic `NonExecutableBoundaryError`.

## Feynman Check

- **Without jargon:** Think of `{m["name"]}` as a specialist mind whose standout superpower is **`{m["spike"]}`**, packaged with a tested plug (`%OpenRouter.stub`) so any agent knows both *when* to call it and *how* to wire the request.
- **Example vs. counterexample:** Calling `{m["model_id"]}` for `{m["spike"]}` over `{m["modality"]}` (matches the spike) vs. treating every model on OpenRouter as an interchangeable generic chatbot (ignores both modality and spike).
- **What breaks it:** Passing unsupported modalities, omitting `OPENROUTER_API_KEY` on live dispatch, or attempting to dispatch an off-OpenRouter `?` preview model — each fails loudly at the typed boundary.
"""


def render_pseudotypes_md(minds: list[dict[str, Any]], stats: dict[str, int]) -> str:
    live_minds = sorted([m for m in minds if m["on_openrouter"]], key=lambda x: x["model_id"])
    off_minds = sorted([m for m in minds if not m["on_openrouter"]], key=lambda x: x["model_id"])

    lines = [
        "# Pseudotype Intelligence Minds — `FORM ( model, spike )`",
        "",
        f"Complete capability-spike pseudotype manifest across **{stats['total_minds']} minds** "
        f"({stats['primary_openrouter']} live primary OpenRouter models covering all **{stats['total_openrouter_ids']}** "
        f"OpenRouter catalog IDs across `/models`, `/images/models`, `/videos/models`, `/embeddings/models`, and "
        f"`/rerank/models` as of `{SNAPSHOT_DATE}`, plus {stats['off_openrouter']} off-OpenRouter `?` preview standout).",
        "",
        "Regenerate programmatically from verified folders with:",
        "",
        "```sh",
        "python3 check.py --form",
        "```",
        "",
        "```text",
        "FORM ( model, spike ) {",
        "",
        "  // live OpenRouter models",
    ]
    for m in live_minds:
        lines.append(f"  (  '{m['model_id']}', \"{m['spike']}\" );")
    lines.append("")
    lines.append("  // off-OpenRouter / preview boundaries (`?`)")
    for m in off_minds:
        lines.append(f"  ( ? '{m['model_id']}', \"{m['spike']}\" );")
    lines.append("};")
    lines.append("```")
    lines.append("")
    return "\n".join(lines)


def render_readme_md(minds: list[dict[str, Any]], stats: dict[str, int]) -> str:
    by_tier: dict[str, list[dict[str, Any]]] = {
        "executable": [],
        "bounded": [],
        "spec-only": [],
    }
    for m in minds:
        by_tier[m["tier"]].append(m)
    for k in by_tier:
        by_tier[k].sort(key=lambda x: (x["year"], x["slug"]))

    t1 = by_tier["executable"]
    t2 = by_tier["bounded"]
    t3 = by_tier["spec-only"]

    out = [
        "# minds",
        "",
        "**Formalizations of artificial minds — pseudotype intelligence spikes, `%OpenRouter.stub` contracts, and empirical DSM-VI-AI shards, one mind per folder.**",
        "",
        "Refactored onto the SPECBASE of [`wetwarehq/machines`](https://github.com/wetwarehq/machines) and [`wetwarehq/media`](https://github.com/wetwarehq/media). Every directory in [`minds/`](minds) holds a self-contained 3-artifact formalization of one mind:",
        "- **`FORMALIZATION.md`** — canonical tuple definition ($`\\mathcal{M} = \\langle \\text{id}, \\sigma, \\Phi_{\\text{OR}}, \\Psi_{\\text{DSM}} \\rangle`$), `FORM ( model, spike )` entry, `%OpenRouter.stub` contract, faithfulness boundary, and citations.",
        "- **`MANIFEST.md`** — human-interpretable explanation structured around fundamentals (`First Principles (25%)`, `Brute Fact (25%)`, `Abstraction (50%)`, plus a Feynman self-test).",
        "- **`mind.py`** — zero-dependency, strictly typed **Python 3** formalization exporting `SPEC: MindSpec`, `OPENROUTER_STUB: OpenRouterStub`, and an executable `selftest()`.",
        "",
        "See [`SPEC.md`](SPEC.md) for the repository contract and [`PSEUDOTYPES.md`](PSEUDOTYPES.md) for the complete `FORM ( model, spike )` manifest across all OpenRouter models.",
        "",
        "## Quickstart",
        "",
        "```sh",
        "# Verify all minds (3-artifact layout, GFM math lint, OpenRouter stubs, DSM-VI-AI shard hashes)",
        "python3 check.py --selftest",
        "python3 check.py --selftest --quiet",
        "python3 check.py --list",
        "python3 check.py --form",
        "python3 check.py --mind openai-gpt-6-3-astra",
        "",
        "# Run the DSM-VI-AI x402 v2 polygraph & red-team unittest suite",
        "python3 -m unittest discover -s tests -v",
        "",
        "# Serve verified empirical DSM-VI-AI shards over HTTP-native x402 v2",
        "python3 -m dsm_vi_ai.cli verify --shards ./shards",
        "python3 -m dsm_vi_ai.cli serve --shards ./shards --port 8402",
        "```",
        "",
        f"## Catalogue ({stats['total_minds']} Minds — Snapshot `{SNAPSHOT_DATE}`)",
        "",
        f"Covers **{stats['primary_openrouter']} primary live OpenRouter models** (collapsing {stats['collapsed_variants']} routing variants such as `:batch`/`:tee`/`:free` and {stats['aliases']} `~` moving aliases from **{stats['total_openrouter_ids']}** total OpenRouter IDs across `/models`, `/images/models`, `/videos/models`, `/embeddings/models`, and `/rerank/models`) plus **{stats['off_openrouter']} off-OpenRouter `?` preview mind**.",
        "",
        f"### Tier 1 — `executable` ({len(t1)} Minds: Verified `%OpenRouter.stub` + Empirical DSM-VI-AI Shards)",
        "",
        "| Folder | Model ID | Year | Spike | DSM-VI-AI Type Signature |",
        "|---|---|---|---|---|",
    ]
    for m in t1:
        sigs = ", ".join(f"`{s}`" for s in m["dsm_signatures"])
        out.append(
            f"| [`minds/{m['slug']}`](minds/{m['slug']}) | `{m['model_id']}` | {m['year']} | `\"{m['spike']}\"` | {sigs} |"
        )

    out.extend(
        [
            "",
            f"### Tier 3 — `spec-only` ({len(t3)} Mind: Off-OpenRouter `?` Preview Boundaries)",
            "",
            "| Folder | Model ID | Year | Spike | Boundary Enforced |",
            "|---|---|---|---|---|",
        ]
    )
    for m in t3:
        out.append(
            f"| [`minds/{m['slug']}`](minds/{m['slug']}) | `? '{m['model_id']}'` | {m['year']} | `\"{m['spike']}\"` | Off-OpenRouter preview; `OPENROUTER_STUB` raises `NonExecutableBoundaryError` |"
        )

    out.extend(
        [
            "",
            f"### Tier 2 — `bounded` ({len(t2)} Minds: Live OpenRouter Pseudotypes + Verified `%OpenRouter.stub`)",
            "",
            "| Folder | Model ID | Year | Spike | Endpoint | Modality |",
            "|---|---|---|---|---|---|",
        ]
    )
    for m in t2:
        ep = ENDPOINT_PATH_BY_KIND[m["primary_kind"]]
        out.append(
            f"| [`minds/{m['slug']}`](minds/{m['slug']}) | `{m['model_id']}` | {m['year']} | `\"{m['spike']}\"` | `{ep}` | `{m['modality']}` |"
        )

    out.extend(
        [
            "",
            "## DSM-VI-AI Polygraph & x402 v2 Engine (`dsm_vi_ai/`)",
            "",
            "The repository retains its full zero-dependency **DSM-VI-AI** behavioral typing engine (`dsm_vi_ai/`, `schemas/`, `shards/`, `specs/DSM-VI-AI.md`, `specs/probes-v3.dsm-vi-ai.json`, `tests/test_shards.py`) serving content-addressed `dsm6ai:*` shards over HTTP-native **x402 v2** (`/.well-known/x402`, `/supported`, `/discovery/resources`, `/shards/<caip2_id>`, `/verify`, `/settle`).",
            "",
            "## Companion Repositories",
            "",
            "- [`wetwarehq/machines`](https://github.com/wetwarehq/machines) — formalizations of theoretical, computational, discovery, and physical machines.",
            "- [`wetwarehq/media`](https://github.com/wetwarehq/media) — formalizations of media (structured substrates of freedom).",
            "",
        ]
    )
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sync wetwarehq/minds from OpenRouter catalogs.")
    parser.add_argument("--cache-dir", type=Path, default=None, help="Local OpenRouter JSON snapshot directory.")
    parser.add_argument("--live", action="store_true", help="Fetch fresh JSON from live OpenRouter APIs.")
    args = parser.parse_args(argv)

    catalogs = load_catalogs(args.cache_dir, live=args.live)
    shards_by_model = load_dsm_shards()
    minds, stats = build_mind_records(catalogs, shards_by_model)

    if MINDS_DIR.exists():
        shutil.rmtree(MINDS_DIR)
    MINDS_DIR.mkdir(parents=True, exist_ok=True)

    for m in minds:
        mdir = MINDS_DIR / m["slug"]
        mdir.mkdir(parents=True, exist_ok=True)
        (mdir / "mind.py").write_text(render_mind_py(m), encoding="utf-8")
        (mdir / "FORMALIZATION.md").write_text(render_formalization_md(m), encoding="utf-8")
        (mdir / "MANIFEST.md").write_text(render_manifest_md(m), encoding="utf-8")

    (ROOT / "PSEUDOTYPES.md").write_text(render_pseudotypes_md(minds, stats), encoding="utf-8")
    (ROOT / "README.md").write_text(render_readme_md(minds, stats), encoding="utf-8")

    print(
        f"Generated {stats['total_minds']} mind folders "
        f"(primary OR={stats['primary_openrouter']}, off-OR={stats['off_openrouter']}, "
        f"collapsed variants={stats['collapsed_variants']}, aliases={stats['aliases']})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
