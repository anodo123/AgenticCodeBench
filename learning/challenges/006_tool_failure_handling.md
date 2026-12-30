# Challenge 006: Tool Failure Handling

Read `learning/COACH.md` first. Ask one design question at a time; do not dump this question bank or coach notes on the learner.

## Scenario

Attempt division by zero through the registered tool and report the real failure.

## What the learner should learn

- Catch the real tool exception at the execution boundary.
- Send structured failure evidence back to the model.
- Prevent an unsafe repeated attempt.

## Setup and boundaries

Definition: `challenges/006_tool_failure_handling.json`. Solution: `src/agentic_code_bench/solutions/challenge_006_tool_failure_handling.py`.
Evaluator: `tests/challenges/test_challenge_006_tool_failure_handling.py`. Provided environment: `core/tools.py; core/model.py`.
The core tools and local service simulations are supplied fixtures. The exercise is to implement independent orchestration. Inspect their contracts; do not rewrite the evaluator or manufacture observations.

## Output contract

Dictionary: failure steps, status, result, call_count, model_turn_count.
The checked-out definition and evaluator are authoritative. The JSON `expected` section is evaluator-only and must never enter runtime model messages or supply results.

## Start the conversation

The model retries the identical division after receiving ZeroDivisionError. Where must the no-retry rule be enforced?

## Design questions and coach notes

Ask the question first. Give its hint only after an incomplete attempt. Consult the review criteria after the learner responds; they are conceptual feedback, not an implementation to copy.

### Decision 1

Should the tool hide the exception, or should orchestration translate it?

Hint: Keep domain behavior separate from dialogue.

Coach review criteria: Preserve the real failure and translate at the orchestration boundary.

### Decision 2

What failure fields and identifiers let the model respond honestly?

Hint: A bare failed string loses provenance.

Coach review criteria: Return structured type/message evidence linked to the original call_id.

### Decision 3

How many calls and turns occurred when execution failed once and the model explained it?

Hint: Failed attempts still happened.

Coach review criteria: Count attempts and model turns independently; do not count only successful calls.

## Design checkpoint

Summarize the agreed state transitions, tool arguments and results, evidence provenance, independent limits, failure handling and completion conditions. Resolve material gaps before implementation. Routine naming is the coach responsibility. Ask for implementation approval only if it has not already been given.

## Verification

Test mode: **live**. Install with `uv sync --locked --extra dev`.
Use the same selected-challenge command in either edition:

```sh
uv run acb check 006 --live
```

`--live` explicitly permits billable API calls and displays evaluator output.
Set local `OPENAI_API_KEY` and `OPENAI_MODEL` first. Without that flag, mixed
challenges select local cases only; early live-only challenges refuse to run.
Offline/scripted tests do not establish real-model behavior. Read
`learning/GETTING_STARTED.md` for setup and expected initial stub failures.
Never run billable tests without the learner's authorization.

## Review and report

Use `learning/PROGRESS_TEMPLATE.md`. Record the learner answer, feedback and revised decision for each discussed question, plus actual test evidence. End with one transfer question: change an assumption in this scenario and ask what invariant must still hold. Do not mark the challenge verified just because an assistant generated code.
