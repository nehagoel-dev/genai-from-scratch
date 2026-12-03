# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A public notebook of exercises the owner writes by hand. Code in the exercise folders (`python/`, `llm/`, `rag/`, `agents/`, `web/`, `db/`, `coding/`) is written without AI. Tooling and repo-level tests live outside them.

## Commands

- `make test`: run all tests
- `make lint`: run ruff
- `uv run pytest tests/test_smoke.py::test_every_exercise_folder_has_a_readme`: run one test
- `uv add <package>` / `uv add --dev <package>`: add a dependency

GitHub Actions runs `make lint` and `make test` on every push. Pytest uses `importlib` import mode so exercise folders can reuse test file names.

## Working rules

- Plan before editing and wait for my go-ahead.
- Write or update tests with every change and run them before you say done.
- Keep each change small enough to review in one sitting, about 200 changed lines.
- In every plan, name the trade-offs and the alternative you rejected.
- Never rewrite a function marked `# HANDWRITTEN`: review it and tell me what to fix.
- Read keys from environment variables and never commit secrets.
- Never write or change code under `python/`, `llm/`, `rag/`, `agents/`, `web/`, `db/` or `coding/`; you may review it and tell me what to fix.
