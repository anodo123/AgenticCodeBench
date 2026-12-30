# Challenge 001: Single Tool

Read `learning/COACH.md` first. Ask one design question at a time; do not dump this question bank or coach notes on the learner.

## Scenario

Calculate a triangle area through the only available tool.

## What the learner should learn

- Separate schema availability from an actual function call.
- Dispatch and execute returned arguments locally.
- Return the required numeric type from real execution.

## Setup and boundaries

Definition: `challenges/001_single_tool.json`. Solution: `src/agentic_code_bench/solutions/challenge_001_single_tool.py`.
Evaluator: `tests/challenges/test_challenge_001_single_tool.py`. Provided environment: `core/tools.py; core/tool_execution.py`.
The core tools and local service simulations are supplied fixtures. The exercise is to implement independent orchestration. Inspect their contracts; do not rewrite the evaluator or manufacture observations.

## Output contract

Exact numeric result and type, produced by the selected tool.
The checked-out definition and evaluator are authoritative. The JSON `expected` section is evaluator-only and must never enter runtime model messages or supply results.

## Start the conversation

An SDK response contains a tool definition and a text answer, but no function_call. What can your application truthfully claim it executed?

## Design questions and coach notes

Ask the question first. Give its hint only after an incomplete attempt. Consult the review criteria after the learner responds; they are conceptual feedback, not an implementation to copy.

### Decision 1

Where does the model responsibility end, and what evidence proves Python execution?

Hint: Separate proposing a call from running the function.

Coach review criteria: Require an actual function_call and a locally observed result; a listed schema is not execution.

### Decision 2

How would dispatch prevent the model from invoking an arbitrary Python function?

Hint: Think about capability boundaries rather than trusting a name.

Coach review criteria: Use only the exposed names and the executable registry; validate JSON object arguments.

### Decision 3

Why can a mathematically correct value still fail this evaluator?

Hint: Inspect the output type contract.

Coach review criteria: Normalize integral results as required without reading expected; distinguish bool, int, float and strings.

## Design checkpoint

Summarize the agreed state transitions, tool arguments and results, evidence provenance, independent limits, failure handling and completion conditions. Resolve material gaps before implementation. Routine naming is the coach responsibility. Ask for implementation approval only if it has not already been given.

## Verification

Test mode: **live**. Install with `uv sync --locked --extra dev`.
Use the same selected-challenge command in either edition:

```sh
uv run acb check 001 --live
```

`--live` explicitly permits billable API calls and displays evaluator output.
Set local `OPENAI_API_KEY` and `OPENAI_MODEL` first. Without that flag, mixed
challenges select local cases only; early live-only challenges refuse to run.
Offline/scripted tests do not establish real-model behavior. Read
`learning/GETTING_STARTED.md` for setup and expected initial stub failures.
Never run billable tests without the learner's authorization.

## Review and report

Use `learning/PROGRESS_TEMPLATE.md`. Record the learner answer, feedback and revised decision for each discussed question, plus actual test evidence. End with one transfer question: change an assumption in this scenario and ask what invariant must still hold. Do not mark the challenge verified just because an assistant generated code.
