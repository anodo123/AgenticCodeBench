# Agentic Code Bench — learner edition

Build agents one capability at a time, from the first tool call to safe,
evidence-based workflows. **All 15 solution modules in this edition are
unfinished.** The challenge definitions, tools and evaluators are supplied.

The reference implementations live on `main`. This branch is a practice starter;
the public history and fixtures are not intended to hide answers securely.

## Start here

```powershell
git switch -c my-learning
uv sync --extra dev
```

Use Python 3.12+. Create `.env` from `.env.example` locally and configure your
own credentials when ready for real-model testing. `.env`, virtual environments,
logs and private progress reports are ignored and must not be committed.

Read [the learning guide](learning/README.md). Then tell your coding assistant:

> Read learning/COACH.md and learning/challenges/001_single_tool.md. Start with
> the scenario and opening design question. Let me reason before giving hints.

The prompts work in any environment that can read files or accept pasted text.
Your assistant should discuss meaningful engineering decisions, then implement
only when asked. You may also write all the code yourself.

## What is supplied

- `challenges/`: questions, schemas and evaluator-only fixtures.
- `src/agentic_code_bench/core/`: working tools and local service simulations.
- `src/agentic_code_bench/solutions/`: importable solution stubs with preserved
  interfaces, public questions, learning goals and output contracts.
- `tests/challenges/`: unchanged behavior evaluators.
- `learning/`: shared coach prompt, one lesson per challenge, and report template.

Stubs raise `NotImplementedError` before calling a model. Do not change tests to
make unfinished work pass. Never derive runtime results from `expected`.

## Verify one lesson

```powershell
uv run pytest --collect-only -q
uv run pytest tests/challenges/test_challenge_001_single_tool.py -v -s --run-live
```

The second command calls the real model and may cost money. Known live cases
are skipped without `--run-live`; collection alone makes no API calls.
For mixed advanced challenges, use `-k "not live_agent"` for local checks and
`-k live_agent --run-live -s` for the selected live cases. Offline model scripts
are useful contract checks, but do not demonstrate live agent behavior.

Use [the report template](learning/PROGRESS_TEMPLATE.md) to document your design,
feedback, test evidence and what you can explain. Next lessons and exact test
modes are listed in [the curriculum](learning/README.md).

## Maintainers

This edition is generated from a committed `main` revision; provenance is in
`.learner-release.json`. Work on a personal branch. Do not merge the stubs back
into `main` or refresh this branch over someone's work. See the learning guide
for the repeatable release command. Nothing is pushed automatically.

MIT licensed; see [LICENSE](LICENSE).
