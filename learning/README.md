# Learn Agentic Code Bench

New here? [Start from here](../START_FROM_HERE.md): paste the startup prompt
into your coding assistant and let it prepare the environment before asking
the first design question. If the learner checkout is already open, simply say **Start from here**.
You do not need to complete terminal setup before giving the assistant that prompt.

The commands below are the manual alternative. The
[fresh-clone walkthrough](GETTING_STARTED.md) covers configuration, testing,
private reports, and troubleshooting if you prefer to set up the project yourself.

```sh
git clone --branch learner https://github.com/anodo123/AgenticCodeBench.git
cd AgenticCodeBench
git switch -c my-learning
uv sync --locked --extra dev --python 3.12
uv run acb doctor
uv run acb list
uv run acb start 001
```

If already in the learner checkout, create your own branch and start at sync.
Python 3.12+ and uv are required. Credentials stay in your own ignored `.env`;
copying an environment from another machine is not supported.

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

| Challenges | Evaluator mode | Command |
| --- | --- | --- |
| 001-007 | Real model | `uv run acb check NNN --live` |
| 008-012 | Local scripted model | `uv run acb check NNN` |
| 013-015 | Local domain checks | `uv run acb check NNN` |
| 013-015 | Real-agent integration | `uv run acb check NNN --live` |

Set local `OPENAI_API_KEY` and `OPENAI_MODEL` before a live run. The CLI refuses
to start billable tests implicitly, and displays the selected evaluator output.
A configured key/model does not prove account access. Explicit
`solve(model="...")` arguments take precedence over `OPENAI_MODEL`; the legacy
reference fallback is not assumed to be available to new readers.

With raw pytest on the learner edition, `--run-live` is the opt-in flag. The
`acb` command handles that flag for you. It is an accidental-spend guard for
known tests, not a network sandbox. New billable tests must be marked/named
`live_agent`. No live model calls are made by the project's CI workflow.

Run `uv run acb report NNN` to create private notes from
[the report template](PROGRESS_TEMPLATE.md), then capture your decisions,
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


## Working together

Report unclear instructions or reproducible failures using the learner-problem
issue template. Keep exercise solutions on your personal branch; reference
improvements target `main`. See [the contribution guide](../CONTRIBUTING.md).
New challenges are developed and reviewed on `main`, then released as learner
stubs. Learner feedback should improve explanations and evaluation, not remove
the engineering decisions the exercises are intended to teach.
