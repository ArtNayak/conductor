# Contributing

Thanks for helping. This project is built in documented phases with strict structure, so changes stay reviewable and the app can keep growing for years. Please read this page before opening a pull request.

## Ground rules

1. **Docs before code.** Every change maps to a task in `docs/phases/` and a module spec in `docs/modules/`. If your change isn't covered, open an issue first or propose the spec change in your PR.
2. **Respect the structure.** Files go only where `docs/specs/REPO_STRUCTURE.md` or the module spec says. No new top-level folders without an ADR.
3. **Architecture decisions are ADRs.** To change a decision in `docs/adr/`, propose a new ADR (copy `0000-template.md`) that supersedes it.
4. **Privacy and safety are non-negotiable:** no telemetry; all outbound HTTP through `core/net.py`; all tool execution through the permission engine; no secrets anywhere except the OS keychain; no GPL/AGPL runtime dependencies (ADR-0015).
5. **AI-assisted contributions** (Claude Code or others) must follow `CLAUDE.md`. Humans follow the same workflow.

## Getting set up

Follow the build guide for your OS:
[`BUILD_LINUX.md`](docs/build/BUILD_LINUX.md) · [`BUILD_WINDOWS.md`](docs/build/BUILD_WINDOWS.md) · [`BUILD_MAC.md`](docs/build/BUILD_MAC.md).

```bash
uv sync
uv run python scripts/dev.py check
```

## Workflow

1. Pick an unticked task from the current phase (see `docs/STATUS.md`) or an issue labelled `good first task`.
2. Comment on the issue/task to claim it.
3. Branch from `main`: `feat/P3-07-mcq-grader`, `fix/P2-11-meter-overflow`, `docs/adr-0036-...`.
4. Follow the task lifecycle in `docs/WORKFLOW.md` (understand → plan → spec check → tests first → implement → verify → document → record → commit).
5. Open a PR using the template. CI must be green on all three OSes.
6. One approving review from the maintainer; squash-merge.

## Commit messages

[Conventional Commits](https://www.conventionalcommits.org/) with module scope and task ID:

```
feat(evals): add Wilson intervals to skill scores (P3-10)
fix(tools): resolve symlinks before root containment check (P5-02)
docs(adr): propose ADR-0036 remote MCP servers
```

Types: `feat`, `fix`, `docs`, `test`, `refactor`, `perf`, `build`, `ci`, `chore`, `sec`.

## Pull request checklist

- [ ] Task ID(s) and module spec linked.
- [ ] Tests added/updated; `scripts/dev.py check` green.
- [ ] Module spec updated if interfaces, tables, endpoints, events or config changed.
- [ ] `CHANGELOG.md` updated under `[Unreleased]` for user-visible changes.
- [ ] `THIRD_PARTY_NOTICES.md` updated for new dependencies/models/datasets/binaries; licence gate passes.
- [ ] Screenshots for UI changes (light and dark, 100% and 150% scale).
- [ ] No secrets, personal data or large binaries committed.

## Code style

See `docs/specs/CODING_STANDARDS.md`: ruff + mypy strict for Python, clang-format/clang-tidy for C++, QML uses `Theme.qml` tokens and `qsTr()` for every string.

## Adding things that multiply

New engine, grader, tool, parser, slash command, blueprint node or cloud provider preset: implement the registry protocol for that module (ADR-0019) and register it. Don't add `if type == ...` branches to callers.

## Reporting bugs and security issues

- Bugs: open an issue with the bug report template and attach the redacted diagnostics zip.
- Security: **never** in public issues — see `SECURITY.md`.

## Licence of contributions

By contributing you agree your contribution is licensed under Apache-2.0 (inbound = outbound). Add the SPDX header to new source files. Content in `docs-content/` is CC BY 4.0 and must be your own writing.

## Code of conduct

Be respectful and constructive. Harassment or discrimination isn't tolerated; the maintainer may remove comments or block participants who violate this.
