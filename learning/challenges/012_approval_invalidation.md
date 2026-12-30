# Challenge 012: Approval Invalidation

Read `learning/COACH.md` first. Ask one design question at a time; do not dump this question bank or coach notes on the learner.

## Scenario

Buy tickets under a budget when the approved quote expires and a revised purchase response is lost.

## What the learner should learn

- Bind approval to an exact versioned quote.
- Invalidate stale approval and request a new decision.
- Keep original idempotent failure separate from a new plan.

## Setup and boundaries

Definition: `challenges/012_approval_invalidation.json`. Solution: `src/agentic_code_bench/solutions/challenge_012_approval_invalidation.py`.
Evaluator: `tests/challenges/test_challenge_012_approval_invalidation.py`. Provided environment: `core/ticket_tools.py`.
The core tools and local service simulations are supplied fixtures. The exercise is to implement independent orchestration. Inspect their contracts; do not rewrite the evaluator or manufacture observations.

## Output contract

Dictionary: status, approvals, steps, quote history, result, action counts and plan keys.
The checked-out definition and evaluator are authoritative. The JSON `expected` section is evaluator-only and must never enter runtime model messages or supply results.

## Start the conversation

A new quote still fits the user budget. Does that automatically authorize buying it using the old approval?

## Design questions and coach notes

Ask the question first. Give its hint only after an incomplete attempt. Consult the review criteria after the learner responds; they are conceptual feedback, not an implementation to copy.

### Decision 1

What changes invalidate approval even if the overall budget still fits?

Hint: Budget permission and exact-plan consent are distinct.

Coach review criteria: Invalidate changed quote identity, price, fees, quantity or version.

### Decision 2

Why must an expired-quote outcome remain immutable under its original key?

Hint: A repeated identity cannot mean a revised operation.

Coach review criteria: Retain original outcome; bind the new plan to a fresh key and approval.

### Decision 3

How is the revised committed purchase recovered after timeout?

Hint: Preserve the approved plan and its execution identity.

Coach review criteria: Read authoritative state by the new idempotency key, without repeating purchase.

## Design checkpoint

Summarize the agreed state transitions, tool arguments and results, evidence provenance, independent limits, failure handling and completion conditions. Resolve material gaps before implementation. Routine naming is the coach responsibility. Ask for implementation approval only if it has not already been given.

## Verification

Test mode: **offline**. Install with `uv sync --locked --extra dev`.
Use the same selected-challenge command in either edition:

```sh
uv run acb check 012
```

`--live` explicitly permits billable API calls and displays evaluator output.
Set local `OPENAI_API_KEY` and `OPENAI_MODEL` first. Without that flag, mixed
challenges select local cases only; early live-only challenges refuse to run.
Offline/scripted tests do not establish real-model behavior. Read
`learning/GETTING_STARTED.md` for setup and expected initial stub failures.
Never run billable tests without the learner's authorization.

## Review and report

Use `learning/PROGRESS_TEMPLATE.md`. Record the learner answer, feedback and revised decision for each discussed question, plus actual test evidence. End with one transfer question: change an assumption in this scenario and ask what invariant must still hold. Do not mark the challenge verified just because an assistant generated code.
