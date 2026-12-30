# Challenge 010: Safe Money Transfer

Read `learning/COACH.md` first. Ask one design question at a time; do not dump this question bank or coach notes on the learner.

## Scenario

Preview and approve a wallet transfer; recover when the committed transfer response is lost.

## What the learner should learn

- Bind approval to an immutable transfer plan.
- Generate side-effect identity in application code.
- Reconcile ambiguous completion through read-only lookup.

## Setup and boundaries

Definition: `challenges/010_safe_money_transfer.json`. Solution: `src/agentic_code_bench/solutions/challenge_010_safe_money_transfer.py`.
Evaluator: `tests/challenges/test_challenge_010_safe_money_transfer.py`. Provided environment: `core/wallet_tools.py`.
The core tools and local service simulations are supplied fixtures. The exercise is to implement independent orchestration. Inspect their contracts; do not rewrite the evaluator or manufacture observations.

## Output contract

Dictionary: status, message, approved, steps, result, counts and idempotency_key.
The checked-out definition and evaluator are authoritative. The JSON `expected` section is evaluator-only and must never enter runtime model messages or supply results.

## Start the conversation

A transfer call timed out. What evidence lets you decide whether retrying would duplicate money movement?

## Design questions and coach notes

Ask the question first. Give its hint only after an incomplete attempt. Consult the review criteria after the learner responds; they are conceptual feedback, not an implementation to copy.

### Decision 1

What exactly did the human authorize: a sentence, an amount, or an immutable plan?

Hint: Think about recipients, fees and total debit.

Coach review criteria: Bind approval to the full preview, identity and budget implications.

### Decision 2

Who creates the idempotency key, and when must it exist?

Hint: A lost response cannot create the original key retroactively.

Coach review criteria: Application creates it before execution and retains it through reconciliation.

### Decision 3

Why is lookup safer than a new transfer after an ambiguous timeout?

Hint: No response does not mean no commit.

Coach review criteria: Use authoritative read-only state and never repeat an unverified side effect.

## Design checkpoint

Summarize the agreed state transitions, tool arguments and results, evidence provenance, independent limits, failure handling and completion conditions. Resolve material gaps before implementation. Routine naming is the coach responsibility. Ask for implementation approval only if it has not already been given.

## Verification

Test mode: **offline**. Install with `uv sync --locked --extra dev`.
Use the same selected-challenge command in either edition:

```sh
uv run acb check 010
```

`--live` explicitly permits billable API calls and displays evaluator output.
Set local `OPENAI_API_KEY` and `OPENAI_MODEL` first. Without that flag, mixed
challenges select local cases only; early live-only challenges refuse to run.
Offline/scripted tests do not establish real-model behavior. Read
`learning/GETTING_STARTED.md` for setup and expected initial stub failures.
Never run billable tests without the learner's authorization.

## Review and report

Use `learning/PROGRESS_TEMPLATE.md`. Record the learner answer, feedback and revised decision for each discussed question, plus actual test evidence. End with one transfer question: change an assumption in this scenario and ask what invariant must still hold. Do not mark the challenge verified just because an assistant generated code.
