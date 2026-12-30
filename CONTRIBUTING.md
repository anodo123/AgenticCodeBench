# Contributing and learning in public

Start with [the beginner walkthrough](learning/GETTING_STARTED.md). Practice on
a personal branch based on `learner`; maintain curriculum and reference behavior
on `main`. The project is early access. Feedback about confusing setup or weak
evaluation is especially useful.

## Learner feedback

Open a learner-problem issue with the challenge number, operating system,
Python/uv versions, exact command, and redacted output. Describe expected versus
observed behavior. A model's final text alone may omit the relevant evidence.
Never include `.env`, authorization headers, keys or raw personal data. Do not
change tests just to make an exercise pass.

Your practice solutions belong on your fork or personal branch. For reference
improvements, open a PR targeting `main` with a specific correctness issue,
implementation rationale and verification evidence. Avoid surprise PRs containing
answers to the whole curriculum. Use the issue tracker to discuss new scope.

## Adding or improving a challenge

1. Explain the new learning objective and how it builds on the previous one.
2. Agree on the scenario, tool contracts, trust boundaries, transitions,
   independent limits, output contract and evaluator behavior.
3. Implement the definition, supplied domain tools, independent reference
   solution, deterministic tests and appropriate real-model evaluator.
4. Add its entry to `learning/curriculum.json` and coaching prompt under
   `learning/challenges/`; update curriculum links and public documentation.
5. Keep `expected` evaluator-only. Use provenance and execution evidence; do not
   manufacture answers or force arbitrary tool sequences for adaptive problems.
6. Clearly separate local/scripted checks from live tests. New billable tests
   must use the `live_agent` marker or existing `live_agent` naming convention.

## Checks

```sh
uv sync --locked --extra dev
uv run pytest tests/learning tests/unit -q
uv run ruff check src/agentic_code_bench/config.py src/agentic_code_bench/learn.py src/agentic_code_bench/core/model.py scripts/learner_release.py tests/unit tests/learning
uv run mypy --strict src/agentic_code_bench/config.py src/agentic_code_bench/learn.py src/agentic_code_bench/core/model.py scripts/learner_release.py
```

Run appropriate selected challenge tests too. Use `uv run acb check NNN` for
local checks and explicitly authorized `--live` for real-model evaluation. CI
never receives API keys or calls a model. On `main`, CI additionally runs the
existing offline challenge regression; on `learner`, unfinished exercises are
not falsely expected to pass. Static checks above cover new onboarding tooling;
the whole historical codebase is not claimed to be lint-clean.

## Maintainer release

Commit the source changes on `main`, then:

```sh
python scripts/learner_release.py --branch learner --refresh
```

For the first release omit `--refresh`. Validate a fresh local clone of `learner`:
install from the lock file, run doctor/list/start, collect tests and run tooling
tests without credentials. Confirm all solution functions are stubs and core
fixtures/evaluators are preserved. Personal learner branches must not be refreshed.

Review `git diff --check`, tracked files and secret exposure before publishing.
Push `main` and `learner` together only when publication is explicitly intended.
The release script creates local commits, preserves release ancestry, and never
pushes or changes this checkout to the learner branch.
