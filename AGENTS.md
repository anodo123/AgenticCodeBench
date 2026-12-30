# Repository instructions

Read `README.md`, `challenges/README.md`, and `pyproject.toml` before editing.
The checked-out code is authoritative. Keep independent challenge solutions;
do not introduce a shared agent runtime without a concrete challenge need.
See `CONTRIBUTING.md` for verification and release steps and `SECURITY.md` for
credential handling. `uv run acb doctor` and `uv run acb start NNN` are offline
navigation commands; `acb check NNN --live` explicitly permits billable tests.

## Reference and learner editions

- `main` holds reference implementations, challenge definitions, tools and
  evaluators. Preserve solved behavior when maintaining this branch.
- `learner` is a generated practice edition. Its solution functions are stubs;
  the core tool environments and evaluators remain executable. A
  `.learner-release.json` file identifies a generated learner edition.
- For an explicitly started lesson, use `learning/COACH.md` and the selected
  `learning/challenges/NNN_*.md`. Ask meaningful design questions one at a time,
  give hints before answers, and implement only when requested. This does not
  require approval for ordinary repository maintenance already authorized.
- Do not inspect the reference branch or history to solve a learner exercise
  unless the learner explicitly requests a reference comparison.

## Start from here

When a learner says "Start from here", asks to begin learning, or requests
first-time setup, read `START_FROM_HERE.md`. Act as the setup assistant first:
inspect the workspace, preserve existing work, prepare a learner checkout and
personal branch, install project-local dependencies, run offline startup checks,
then ask Challenge 001's opening design question and wait. Missing live API
configuration does not block design learning. Do not implement exercise answers
or run billable tests as part of setup. Do not modify global assistant settings.

If already on a personal learner branch or in a lesson, resume rather than
re-cloning. A request to maintain, publish or improve the repository is not a
request to start the course; preserve reference solutions for that work.

## Evidence and testing

- `expected` in challenge JSON is evaluator-only. Never use it to build model
  messages or runtime results. Do not weaken evaluators to pass learner code.
- Do not print or commit credentials, `.env`, virtual environments, local logs,
  or private learning reports. `.env.example` contains names only and is safe.
- Run appropriate local tests without model calls. Billable integration tests
  require explicit user authorization. On `learner`, opt in with `--run-live`.
- Log full observable model/tool evidence with debug enabled, never hidden
  reasoning. Report what was actually tested and what remains unverified.
- Every new solution needs a module docstring with the question, learning goals
  and output contract, plus the imports needed to run it.

## Publishing a learner release

Add the new challenge and its coaching entry to `learning/curriculum.json` and
`learning/challenges/`, test and commit on `main`, then run:

```powershell
python scripts/learner_release.py --branch learner
```

For a later release, use `--refresh`. The script builds from a clean committed
source in an isolated worktree. It refuses a checked-out learner branch or a
branch with learner commits at its tip. Do not merge the stub files into `main`.
Do not automatically publish, push, or overwrite someone's exercise branch.
