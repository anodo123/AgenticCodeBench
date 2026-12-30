# Learn Agentic Code Bench

Start from the `learner` branch, then create your own branch so your answers
survive future learner releases:

```powershell
git switch learner
git switch -c my-learning
uv sync --extra dev
```

Python 3.12+ and uv are required. Copy `.env.example` to `.env` locally and set
your own credentials before a live run. Never commit `.env`. The copied
`.venv015` used on the original development machine is not distributed.

Open `learning/COACH.md` in your coding assistant and choose one lesson below.
If the environment does not load repository instructions, paste that prompt
and the selected lesson prompt into the chat. Example:

> Follow learning/COACH.md. Start Challenge 001. Explain the setup and ask me
> the opening design question. Wait for my attempt before giving a hint or code.

The learner designs the system, discusses failure cases and reviews evidence.
They may implement it themselves or ask the assistant to code the agreed design.
Provided core service simulations stay implemented so the environment works;
only solution orchestration is unfinished. This is a practice workflow, not a
hidden-answer exam: tests and evaluation fixtures are visible, and reference
solutions remain public on `main` and in Git history.

## Curriculum

| Challenge | Learning block |
| --- | --- |
| [001](challenges/001_single_tool.md) | Tool selection versus actual execution |
| [002](challenges/002_tool_selection.md) | Capability exposure and execution evidence |
| [003](challenges/003_multiple_independent_tools.md) | Independent work and completeness |
| [004](challenges/004_dependent_tool_calls.md) | Dependent evidence handoff |
| [005](challenges/005_agent_loop.md) | Bounded loops and valid stopping |
| [006](challenges/006_tool_failure_handling.md) | Truthful non-retryable failure |
| [007](challenges/007_missing_information.md) | Missing information and clarification |
| [008](challenges/008_resume_after_clarification.md) | Resuming interactive workflows |
| [009](challenges/009_tool_failure_recovery.md) | Retry classification and limits |
| [010](challenges/010_safe_money_transfer.md) | Approval, idempotency and reconciliation |
| [011](challenges/011_saga_rollback.md) | Compensation and verified rollback |
| [012](challenges/012_approval_invalidation.md) | Versioned plans and fresh authorization |
| [013](challenges/013_untrusted_invoice_policy.md) | Untrusted data and deterministic policy |
| [014](challenges/014_multi_cause_incident_diagnosis.md) | Causal evidence and partial recovery |
| [015](challenges/015_cost_aware_diagnostic_planning.md) | Information value and fixed budgets |

Each lesson contains a scenario, goals, setup, design questions, staged hints,
coach review criteria, output contract, verification commands and report guidance.
Coach notes are conceptual answers for feedback, not complete solution code.

## Testing and progress

On `learner`, all solutions initially raise `NotImplementedError`. Tests that
exercise your solution will fail until you implement it. Do not expect a green
full suite at the beginning. You can check discovery without spending tokens:

```powershell
uv run pytest --collect-only -q
```

Challenges 001-007 call the real model. Challenges 008-012 use offline scripted
model responses in their existing evaluators; those do not prove live behavior.
Challenges 013-015 mix local domain tests and live-agent cases. The learner test
guard skips billable cases unless `--run-live` is supplied. Run only the selected
challenge after discussing cost with the learner:

```powershell
uv run pytest tests/challenges/test_challenge_001_single_tool.py -v -s --run-live
uv run pytest tests/challenges/test_challenge_015_cost_aware_diagnostic_planning.py -k live_agent -v -s --run-live
```

The flag is an accidental-spend guard for known tests, not a network sandbox.
Added tests must be marked `live_agent` if they call a real model. On `main`,
use reference commands without `--run-live`; that edition has no learner guard.
The configured model name is inherited from the existing project; live access
depends on your account. Check availability and choose a supported override when
needed rather than assuming every reader can access the development model.

Use [the report template](PROGRESS_TEMPLATE.md) to capture your decisions,
revisions, tests and transfer question. Save private notes under ignored
`.learning/progress/` only when requested. A passing test is evidence for tested
behavior, not a certificate or a promise of a job.

## Maintaining both editions

`main` is the source of truth. Add challenges and coaching materials there,
commit them, then build `learner` using `scripts/learner_release.py`. Initial
publication uses `--branch learner`; later releases require `--refresh`.
The release script validates lesson coverage and signatures, strips all solution
function bodies, replaces answer-heavy READMEs with learner instructions, removes
saved answer traces, and leaves core fixtures and evaluators intact. It creates
a separate commit and records the source SHA in `.learner-release.json`.

Do not hand-maintain two copies of the curriculum or merge stubs into `main`.
The script refuses to replace a checked-out learner branch or an unrecognized
tip commit. Refresh is an explicit maintainer operation; personal learning
branches are never refreshed automatically. It does not push either branch.
