# Challenge 003: Multiple Independent Tools

Read `learning/COACH.md` first. Ask one design question at a time; do not dump this question bank or coach notes on the learner.

## Scenario

Calculate both rectangle area and perimeter from the same supplied dimensions.

## What the learner should learn

- Collect all actual function calls.
- Validate missing and duplicate work.
- Avoid inventing an execution order requirement.

## Setup and boundaries

Definition: `challenges/003_multiple_independent_tools.json`. Solution: `src/agentic_code_bench/solutions/challenge_003_multiple_independent_tools.py`.
Evaluator: `tests/challenges/test_challenge_003_multiple_independent_tools.py`. Provided environment: `core/tools.py`.
The core tools and local service simulations are supplied fixtures. The exercise is to implement independent orchestration. Inspect their contracts; do not rewrite the evaluator or manufacture observations.

## Output contract

Dictionary: calls containing tool/arguments/result, and call_count.
The checked-out definition and evaluator are authoritative. The JSON `expected` section is evaluator-only and must never enter runtime model messages or supply results.

## Start the conversation

A helper returns only the first function_call. Why can each returned value be correct while the agent still fails the task?

## Design questions and coach notes

Ask the question first. Give its hint only after an incomplete attempt. Consult the review criteria after the learner responds; they are conceptual feedback, not an implementation to copy.

### Decision 1

How do you know all requested independent work was completed?

Hint: Compare required capabilities with observed executions.

Coach review criteria: Check coverage, duplicates, and actual results; one correct call is insufficient.

### Decision 2

Must area execute before perimeter, and how should the evaluator reflect that?

Hint: Look for a data dependency.

Coach review criteria: No dependency requires an order; evaluate the set of real calls.

### Decision 3

What should be counted when a call is requested but never dispatched?

Hint: Separate intent from execution.

Coach review criteria: Execution evidence and counts must reflect actual attempts, not tool availability.

## Design checkpoint

Summarize the agreed state transitions, tool arguments and results, evidence provenance, independent limits, failure handling and completion conditions. Resolve material gaps before implementation. Routine naming is the coach responsibility. Ask for implementation approval only if it has not already been given.

## Verification

Test mode: **live**. Install with `uv sync --locked --extra dev`.
Use the same selected-challenge command in either edition:

```sh
uv run acb check 003 --live
```

`--live` explicitly permits billable API calls and displays evaluator output.
Set local `OPENAI_API_KEY` and `OPENAI_MODEL` first. Without that flag, mixed
challenges select local cases only; early live-only challenges refuse to run.
Offline/scripted tests do not establish real-model behavior. Read
`learning/GETTING_STARTED.md` for setup and expected initial stub failures.
Never run billable tests without the learner's authorization.

## Review and report

Use `learning/PROGRESS_TEMPLATE.md`. Record the learner answer, feedback and revised decision for each discussed question, plus actual test evidence. End with one transfer question: change an assumption in this scenario and ask what invariant must still hold. Do not mark the challenge verified just because an assistant generated code.
