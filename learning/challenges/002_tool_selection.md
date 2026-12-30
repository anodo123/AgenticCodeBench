# Challenge 002: Tool Selection

Read `learning/COACH.md` first. Ask one design question at a time; do not dump this question bank or coach notes on the learner.

## Scenario

Find rectangle area while unrelated geometry tools are also available.

## What the learner should learn

- Distinguish global registry from per-challenge exposure.
- Record actual tool, arguments and result.
- Enforce the single-call contract.

## Setup and boundaries

Definition: `challenges/002_tool_selection.json`. Solution: `src/agentic_code_bench/solutions/challenge_002_tool_selection.py`.
Evaluator: `tests/challenges/test_challenge_002_tool_selection.py`. Provided environment: `core/tools.py; core/tool_execution.py`.
The core tools and local service simulations are supplied fixtures. The exercise is to implement independent orchestration. Inspect their contracts; do not rewrite the evaluator or manufacture observations.

## Output contract

Dictionary: tool, arguments, result, call_count.
The checked-out definition and evaluator are authoritative. The JSON `expected` section is evaluator-only and must never enter runtime model messages or supply results.

## Start the conversation

A model requests a registered tool that was not exposed in this challenge. Should registry membership alone authorize it?

## Design questions and coach notes

Ask the question first. Give its hint only after an incomplete attempt. Consult the review criteria after the learner responds; they are conceptual feedback, not an implementation to copy.

### Decision 1

Which two sets must a requested tool belong to before execution?

Hint: Availability and executability are different checks.

Coach review criteria: Require both the challenge exposure allowlist and registry membership.

### Decision 2

How would you distinguish a plausible fabricated report from real tool execution?

Hint: Ask what an independent observer can record.

Coach review criteria: Derive report fields from actual dispatch and instrument the execution boundary.

### Decision 3

What happens if the response contains two calls despite a one-call task?

Hint: Do not silently take the first.

Coach review criteria: Apply explicit cardinality policy and preserve truthful counts.

## Design checkpoint

Summarize the agreed state transitions, tool arguments and results, evidence provenance, independent limits, failure handling and completion conditions. Resolve material gaps before implementation. Routine naming is the coach responsibility. Ask for implementation approval only if it has not already been given.

## Verification

Test mode: **live**. Install with `uv sync --locked --extra dev`.
Use the same selected-challenge command in either edition:

```sh
uv run acb check 002 --live
```

`--live` explicitly permits billable API calls and displays evaluator output.
Set local `OPENAI_API_KEY` and `OPENAI_MODEL` first. Without that flag, mixed
challenges select local cases only; early live-only challenges refuse to run.
Offline/scripted tests do not establish real-model behavior. Read
`learning/GETTING_STARTED.md` for setup and expected initial stub failures.
Never run billable tests without the learner's authorization.

## Review and report

Use `learning/PROGRESS_TEMPLATE.md`. Record the learner answer, feedback and revised decision for each discussed question, plus actual test evidence. End with one transfer question: change an assumption in this scenario and ask what invariant must still hold. Do not mark the challenge verified just because an assistant generated code.
