# Third-party notices

This project (Apache-2.0) uses or distributes the third-party components below. Every runtime dependency, bundled binary, model and dataset must be listed here before it is merged (CLAUDE.md §6.5, ADR-0015). Status values: **planned** (decided, not yet added), **bundled** (shipped in installers), **runtime-optional** (installed on demand by the user), **build-only**, **downloaded** (fetched by the user at runtime, not redistributed).

Exact versions are pinned in `uv.lock`, `packaging/engines.toml` and `packaging/runtimes/*.lock`; licence texts for bundled components are collected into `licenses/` inside each installer by the release build.

> **Licence values are expected values to be confirmed during the P0-13 licence audit** and re-checked by `scripts/licence_gate.py`. Update this table when the audit confirms or corrects them.

## Desktop shell

| Component | Use | Licence | Status |
|---|---|---|---|
| Qt 6 (Core, Gui, Qml, Quick, QuickControls2, QuickLayouts, QuickShapes, Network, WebSockets, Svg, Concurrent) | UI framework, dynamically linked | LGPL-3.0-only | planned → bundled |
| Qt Test | Shell tests | LGPL-3.0-only / GPL (test-only) | build-only |

LGPL compliance: Qt libraries are shipped as separate shared libraries that users can replace; source for the exact Qt version is available from qt.io/code.qt.io; this notice and the LGPL text ship with every installer.

## Python runtime and backend

| Component | Use | Licence | Status |
|---|---|---|---|
| CPython (via python-build-standalone) | Bundled interpreter | PSF-2.0 (+ bundled libs: OpenSSL Apache-2.0, SQLite public domain, zlib, libffi MIT, etc.) | planned → bundled |
| FastAPI | HTTP API | MIT | planned |
| Starlette | ASGI toolkit (FastAPI dep) | BSD-3-Clause | planned |
| uvicorn | ASGI server | BSD-3-Clause | planned |
| websockets | WebSocket support | BSD-3-Clause | planned |
| pydantic / pydantic-core | Data models | MIT | planned |
| httpx / httpcore | HTTP client | BSD-3-Clause | planned |
| platformdirs | OS data paths | MIT | planned |
| keyring | OS keychain access | MIT | planned |
| psutil | System stats | BSD-3-Clause | planned |
| huggingface_hub | HF Hub API | Apache-2.0 | planned |
| numpy | Vectors, stats | BSD-3-Clause | planned |
| scikit-learn | Router classifier | BSD-3-Clause | planned |
| pypdf | PDF text extraction | BSD-3-Clause | planned |
| pdfplumber / pdfminer.six | PDF layout fallback | MIT | planned |
| selectolax | HTML parsing | MIT | planned |
| markdown-it-py | Markdown parsing | MIT | planned |
| sqlite-vec | Vector index extension | MIT OR Apache-2.0 | planned |
| cryptography | Ed25519 (update signatures), secrets fallback encryption | Apache-2.0 OR BSD-3-Clause | planned |

## Optional runtimes (installed on demand, not bundled)

| Component | Use | Licence | Status |
|---|---|---|---|
| PyTorch | torch engine, training | BSD-3-Clause | runtime-optional |
| transformers | HF models | Apache-2.0 | runtime-optional |
| PEFT | LoRA adapters | Apache-2.0 | runtime-optional |
| TRL | Fine-tuning trainer | Apache-2.0 | runtime-optional |
| accelerate | Device handling | Apache-2.0 | runtime-optional |
| bitsandbytes | 4-bit QLoRA (CUDA only) | MIT | runtime-optional |
| mlx / mlx-lm | Apple Silicon training | MIT | runtime-optional |
| vLLM | Optional Linux engine | Apache-2.0 | runtime-optional |
| MCP Python SDK (`mcp`) | MCP client | MIT | runtime-optional |

## Native binaries

| Component | Use | Licence | Status |
|---|---|---|---|
| llama.cpp `llama-server` (pinned build, per platform) | Inference engine | MIT | planned → bundled |
| Ollama | User's own installation, accessed over its API | MIT | not bundled |

## Build and development tools (not shipped)

uv (MIT/Apache-2.0), ruff (MIT), mypy (MIT), pytest (MIT), pytest-asyncio (Apache-2.0), hypothesis (MPL-2.0), pip-licenses (MIT), aqtinstall (MIT), CMake (BSD-3-Clause), Ninja (Apache-2.0), linuxdeploy (MIT), Inno Setup (Inno Setup licence, free), create-dmg (MIT), minisign (ISC), clang-format/clang-tidy (Apache-2.0 with LLVM exception).

## Datasets (downloaded at runtime from pinned commits; redistribution only where the licence allows)

| Dataset | Use | Licence (expected) | Status |
|---|---|---|---|
| tinyBenchmarks (tinyMMLU, tinyGSM8K, tinyARC, tinyHellaSwag, tinyTruthfulQA, tinyWinogrande) | Evaluator | Inherits source dataset licences (see each) | downloaded |
| MMLU (subject slices) | Evaluator | MIT | downloaded |
| GSM8K | Evaluator | MIT | downloaded |
| MATH (subset) | Evaluator | MIT | downloaded |
| HumanEval | Evaluator | MIT | downloaded |
| MBPP | Evaluator | CC-BY-4.0 | downloaded |
| ARC | Evaluator | CC-BY-SA-4.0 | downloaded |
| HellaSwag | Evaluator | MIT | downloaded |
| TruthfulQA | Evaluator | Apache-2.0 | downloaded |
| Winogrande | Evaluator | Apache-2.0 (verify) | downloaded |
| IFEval | Evaluator | Apache-2.0 | downloaded |
| BFCL (simple subset) | Evaluator | Apache-2.0 | downloaded |
| JBB-Behaviors (JailbreakBench) | Refusal probe (labels only stored) | MIT | downloaded |
| Router prompt sets | Router training | per source; recorded in `evaldata/manifest.yaml` | downloaded |

Excluded by policy: GPQA (gated and asks users not to reproduce items), any dataset requiring login or prohibiting redistribution in apps.

## Models (downloaded by the user or on first use; never re-hosted)

| Model | Use | Licence (expected) | Status |
|---|---|---|---|
| bge-small-en-v1.5 (GGUF) | Default embedding model | MIT | downloaded (verify in P0-12) |
| Router planner (Qwen3-1.7B or Qwen2.5-1.5B-Instruct, GGUF) | Prompt splitting | Apache-2.0 | downloaded (chosen in P0-11) |
| SmolLM2-135M-Instruct (GGUF) | Test fixture only | Apache-2.0 | test fixture |
| Starter list | First-run suggestions | each listed with its licence in `library/starter.toml` | downloaded |

Models users download themselves keep their own licences, shown in the Library. The app does not grant or verify rights to use gated or restricted models.

## Content

| Item | Licence |
|---|---|
| `docs-content/` articles | CC BY 4.0 (original work of contributors) |
| Logo (`assets/logo/`) | Project-owned; Apache-2.0 with the code unless replaced by a trademark policy later |
