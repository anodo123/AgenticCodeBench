# Challenge 004: Dependent Tool Calls

Read `learning/COACH.md` first. Ask one design question at a time; do not dump this question bank or coach notes on the learner.

## Scenario

Calculate rectangle area, then calculate a percentage using the returned area.

## What the learner should learn

- Return function_call_output with the matching call_id.
- Preserve previous_response_id.
- Use actual intermediate results.

## Setup and boundaries

Definition: `challenges/004_dependent_tool_calls.json`. Solution: `src/agentic_code_bench/solutions/challenge_004_dependent_tool_calls.py`.
Evaluator: `tests/challenges/test_challenge_004_dependent_tool_calls.py`. Provided environment: `core/model.py; core/tools.py`.
The core tools and local service simulations are supplied fixtures. The exercise is to implement independent orchestration. Inspect their contracts; do not rewrite the evaluator or manufacture observations.

## Output contract

Dictionary: ordered steps with tool/arguments/result, and call_count.
The checked-out definition and evaluator are authoritative. The JSON `expected` section is evaluator-only and must never enter runtime model messages or supply results.

## Start the conversation

The second tool uses the correct number, but the first result was never returned to the model. Has the dependent agent flow been demonstrated?

## Design questions and coach notes

Ask the question first. Give its hint only after an incomplete attempt. Consult the review criteria after the learner responds; they are conceptual feedback, not an implementation to copy.

### Decision 1

Which identifiers connect a tool output to a decision and the next response?

Hint: There are two different relationships.

Coach review criteria: Match call_id to the call and previous_response_id to the preceding response.

### Decision 2

How could a test detect a second argument hard-coded to a known first result?

Hint: Change the observed first result.

Coach review criteria: Inspect the handoff and vary execution results; never derive behavior from expected.

### Decision 3

Would it be valid to execute the second tool before observing the first result?

Hint: An arithmetic coincidence is not a dependency.

Coach review criteria: Only observed upstream evidence can supply the dependent argument.

## Design checkpoint

Summarize the agreed state transitions, tool arguments and results, evidence provenance, independent limits, failure handling and completion conditions. Resolve material gaps before implementation. Routine naming is the coach responsibility. Ask for implementation approval only if it has not already been given.

## Verification

Test mode: **live**. Install with `uv sync --locked --extra dev`.
Use the same selected-challenge command in either edition:

```sh
uv run acb check 004 --live
```

`--live` explicitly permits billable API calls and displays evaluator output.
Set local `OPENAI_API_KEY` and `OPENAI_MODEL` first. Without that flag, mixed
challenges select local cases only; early live-only challenges refuse to run.
Offline/scripted tests do not establish real-model behavior. Read
`learning/GETTING_STARTED.md` for setup and expected initial stub failures.
Never run billable tests without the learner's authorization.

## Review and report

Use `learning/PROGRESS_TEMPLATE.md`. Record the learner answer, feedback and revised decision for each discussed question, plus actual test evidence. End with one transfer question: change an assumption in this scenario and ask what invariant must still hold. Do not mark the challenge verified just because an assistant generated code.
