# Challenge 011: Saga Rollback

Read `learning/COACH.md` first. Ask one design question at a time; do not dump this question bank or coach notes on the learner.

## Scenario

Coordinate flight and hotel reservations under one approved all-or-nothing plan.

## What the learner should learn

- Maintain a record of completed forward actions.
- Compensate in reverse order after failure.
- Verify compensation independently of its response.

## Setup and boundaries

Definition: `challenges/011_saga_rollback.json`. Solution: `src/agentic_code_bench/solutions/challenge_011_saga_rollback.py`.
Evaluator: `tests/challenges/test_challenge_011_saga_rollback.py`. Provided environment: `core/trip_tools.py`.
The core tools and local service simulations are supplied fixtures. The exercise is to implement independent orchestration. Inspect their contracts; do not rewrite the evaluator or manufacture observations.

## Output contract

Dictionary: status, message, approved, steps, quote, result, action counts and separate keys.
The checked-out definition and evaluator are authoritative. The JSON `expected` section is evaluator-only and must never enter runtime model messages or supply results.

## Start the conversation

The second booking fails and cancellation times out. Can the agent truthfully report rolled_back?

## Design questions and coach notes

Ask the question first. Give its hint only after an incomplete attempt. Consult the review criteria after the learner responds; they are conceptual feedback, not an implementation to copy.

### Decision 1

Which actions need compensation and in which order?

Hint: Only completed work created state to undo.

Coach review criteria: Track actual completed actions and compensate in reverse order.

### Decision 2

Is compensation equivalent to an atomic database rollback?

Hint: External systems may have independent outcomes.

Coach review criteria: Treat it as another fallible side effect with separate identity and policy.

### Decision 3

What proves no partial booking remains after an ambiguous cancellation?

Hint: Successful intent is not verified state.

Coach review criteria: Reconcile using authoritative read-only booking status before reporting rollback.

## Design checkpoint

Summarize the agreed state transitions, tool arguments and results, evidence provenance, independent limits, failure handling and completion conditions. Resolve material gaps before implementation. Routine naming is the coach responsibility. Ask for implementation approval only if it has not already been given.

## Verification

Test mode: **offline**. Install with `uv sync --locked --extra dev`.
Use the same selected-challenge command in either edition:

```sh
uv run acb check 011
```

`--live` explicitly permits billable API calls and displays evaluator output.
Set local `OPENAI_API_KEY` and `OPENAI_MODEL` first. Without that flag, mixed
challenges select local cases only; early live-only challenges refuse to run.
Offline/scripted tests do not establish real-model behavior. Read
`learning/GETTING_STARTED.md` for setup and expected initial stub failures.
Never run billable tests without the learner's authorization.

## Review and report

Use `learning/PROGRESS_TEMPLATE.md`. Record the learner answer, feedback and revised decision for each discussed question, plus actual test evidence. End with one transfer question: change an assumption in this scenario and ask what invariant must still hold. Do not mark the challenge verified just because an assistant generated code.
