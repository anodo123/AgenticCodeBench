# Challenge 015: Cost-Aware Diagnostic Planning

Read `learning/COACH.md` first. Ask one design question at a time; do not dump this question bank or coach notes on the learner.

## Scenario

Investigate checkout failures with six credits and diagnostics that differ in cost and coverage.

## What the learner should learn

- Select evidence adaptively instead of following a fixed sequence.
- Compare sampling, scope and source before treating observations as contradictory.
- Reserve credits atomically and reconcile duplicates safely.

## Setup and boundaries

Definition: `challenges/015_cost_aware_diagnostic_planning.json`. Solution: `src/agentic_code_bench/solutions/challenge_015_cost_aware_diagnostic_planning.py`.
Evaluator: `tests/challenges/test_challenge_015_cost_aware_diagnostic_planning.py`. Provided environment: `core/diagnostic_tools.py`.
The core tools and local service simulations are supplied fixtures. The exercise is to implement independent orchestration. Inspect their contracts; do not rewrite the evaluator or manufacture observations.

## Output contract

Dictionary: evidence, hypotheses, limitations, ledger, operations, steps, stopping reason and counts.
The checked-out definition and evaluator are authoritative. The JSON `expected` section is evaluator-only and must never enter runtime model messages or supply results.

## Start the conversation

Traces show payment 429s. A paid provider diagnostic might summarize the same records or provide independent complete counters. What must its catalog entry reveal before you spend?

## Design questions and coach notes

Ask the question first. Give its hint only after an incomplete attempt. Consult the review criteria after the learner responds; they are conceptual feedback, not an implementation to copy.

### Decision 1

What distinguishes new information from an expensive duplicate?

Hint: Coverage, source and the unresolved question matter more than detail.

Coach review criteria: Compare scope, source, sampling, window, freshness and marginal decision value.

### Decision 2

How do you reconcile sampled failures with normal global provider metrics?

Hint: An aggregate can hide an affected cohort.

Coach review criteria: Align cohorts and metric definitions before declaring contradiction; preserve genuine conflicts.

### Decision 3

Credits are reserved, a service commits, and its response is lost. How do you recover without a second charge?

Hint: A key must be bound to a stable operation identity.

Coach review criteria: Application owns incident/snapshot/scope/diagnostic identity, reservation ledger and service idempotency.

### Decision 4

When should the agent stop with credits remaining, and how should cheaper paths be graded?

Hint: Unspent credits and unresolved uncertainty alone are not enough.

Coach review criteria: Continue only for useful affordable evidence; compare quality and coverage before cost.

## Design checkpoint

Summarize the agreed state transitions, tool arguments and results, evidence provenance, independent limits, failure handling and completion conditions. Resolve material gaps before implementation. Routine naming is the coach responsibility. Ask for implementation approval only if it has not already been given.

## Verification

Test mode: **mixed**. Install with `uv sync --locked --extra dev`.
Use the same selected-challenge command in either edition:

```sh
uv run acb check 015
uv run acb check 015 --live
```

`--live` explicitly permits billable API calls and displays evaluator output.
Set local `OPENAI_API_KEY` and `OPENAI_MODEL` first. Without that flag, mixed
challenges select local cases only; early live-only challenges refuse to run.
Offline/scripted tests do not establish real-model behavior. Read
`learning/GETTING_STARTED.md` for setup and expected initial stub failures.
Never run billable tests without the learner's authorization.

## Review and report

Use `learning/PROGRESS_TEMPLATE.md`. Record the learner answer, feedback and revised decision for each discussed question, plus actual test evidence. End with one transfer question: change an assumption in this scenario and ask what invariant must still hold. Do not mark the challenge verified just because an assistant generated code.
