<p align="center"><img src="assets/logo/logo-512.png" width="160" alt="Project logo"></p>

# Conductor (working name)

**Local AI models, measured and orchestrated.** A free, open-source desktop app for Linux, Windows and macOS (Apple Silicon) that scores every model you download on your own CPU, routes each prompt to the model that's best at it, and lets you chat, search your documents, run permissioned file tools and fine-tune models. Everything stays on your machine.

> **Status:** pre-alpha, in active development. See [`docs/STATUS.md`](docs/STATUS.md) and the [roadmap](docs/phases/README.md).

## What it does

| Feature | Release |
|---|---|
| **CPU evaluator** — every model gets category and skill scores (maths, coding, reasoning, knowledge, automation) with error margins; no GPU needed | 1.0 |
| **Auto-select routing** — prompts are classified, mixed prompts split, each part sent to the best installed model | 1.0 |
| **Playground** — streaming chat with llama.cpp (Metal on Apple Silicon), Ollama or your own cloud API keys; one chat can use many models; context meter, auto-compact, chat tree | 1.0 |
| **Library** — search and download from Hugging Face, import GGUF files, use your Ollama models, compare and manage disk space | 1.0 |
| **Tools with permission modes** — models can read/edit files and run commands only through Manual, Accept edits, Plan, Auto or Bypass modes, with approvals, audit log, undo and trash | 1.0 |
| **Knowledge (RAG)** — chat with PDF, text, Markdown and HTML documents, with citations | 1.0 |
| **Separate grading for uncensored/abliterated models** — capability, damage vs. base model, integrity, refusal profile | 1.0 |
| Skills, MCP servers, slash commands, projects, auto-ontology | 1.0–1.1 |
| **Training** — LoRA/QLoRA fine-tuning with live metrics; adapters with safe import/export and hot-switching | 1.2 |
| **Blueprints** — visual node-based workflows | 1.3 |
| **Docs** — offline machine-learning reference | 1.3 |

## Privacy by design

- No telemetry, analytics or crash uploads. Ever.
- Network traffic only for: Hugging Face (search/downloads), your Ollama service, GitHub release checks, and cloud APIs **you** enable.
- Chats, documents, settings and models are stored locally (SQLite + files). API keys live in your OS keychain.
- Details: [`SECURITY.md`](SECURITY.md), [`docs/specs/SECURITY_MODEL.md`](docs/specs/SECURITY_MODEL.md).

## Platform support

| Platform | Tier | Notes |
|---|---|---|
| Linux x86_64 (glibc ≥ 2.35) | 1 | AppImage |
| Windows 10 22H2 / 11 x86_64 | 1 | Installer; code signing via SignPath pending |
| macOS 13+ Apple Silicon | 2 (preview) | Not notarised: approve once in System Settings › Privacy & Security › Open Anyway |

| Engine | Linux | Windows | macOS |
|---|---|---|---|
| llama.cpp | CPU · Vulkan · CUDA | CPU · Vulkan · CUDA | Metal |
| Ollama (your install) | ✓ | ✓ | ✓ |
| torch (1.1) | CPU · CUDA | CPU · CUDA | MPS |
| vLLM (1.3, optional) | NVIDIA | — | — |

## Install

Releases: GitHub Releases page (from v1.0.0). Every artifact has a `.minisig` signature — see [`docs/user/install.md`](docs/user/install.md) (written in P7).

## Build from source

- Linux: [`docs/build/BUILD_LINUX.md`](docs/build/BUILD_LINUX.md)
- Windows: [`docs/build/BUILD_WINDOWS.md`](docs/build/BUILD_WINDOWS.md)
- macOS: [`docs/build/BUILD_MAC.md`](docs/build/BUILD_MAC.md)

Quick version (any OS, after installing the prerequisites in those guides):

```bash
uv sync
uv run python scripts/dev.py check     # lint, types, tests, licence gate
uv run python scripts/dev.py shell     # build and run the desktop app
```

## Architecture in one picture

```
Qt 6 shell (QML UI)  ──HTTP/WS + per-launch secret──▶  Python FastAPI backend (127.0.0.1)
                                                        ├─ engines: llama-server · Ollama · cloud · torch · vLLM
                                                        ├─ evaluator · router · chat · tools · knowledge · …
                                                        └─ SQLite + sqlite-vec · file store · OS keychain
```

More: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) · decisions: [`docs/adr/`](docs/adr/README.md) · modules: [`docs/modules/`](docs/modules/README.md).

## Contributing

Read [`CONTRIBUTING.md`](CONTRIBUTING.md). The project follows a documented, phase-based workflow ([`docs/WORKFLOW.md`](docs/WORKFLOW.md)); AI-assisted contributions must follow [`CLAUDE.md`](CLAUDE.md).

## Licence

Apache-2.0 — see [`LICENSE`](LICENSE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). Models and datasets you download keep their own licences, which the app shows you.
