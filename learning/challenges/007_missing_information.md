# Challenge 007: Missing Information

Read `learning/COACH.md` first. Ask one design question at a time; do not dump this question bank or coach notes on the learner.

## Scenario

Find rectangle area when width is supplied but height is absent.

## What the learner should learn

- Detect an unavailable required input.
- Ask a useful clarification without inventing values.
- Treat zero tool calls as valid needs_input behavior.

## Setup and boundaries

Definition: `challenges/007_missing_information.json`. Solution: `src/agentic_code_bench/solutions/challenge_007_missing_information.py`.
Evaluator: `tests/challenges/test_challenge_007_missing_information.py`. Provided environment: `core/tools.py; core/model.py`.
The core tools and local service simulations are supplied fixtures. The exercise is to implement independent orchestration. Inspect their contracts; do not rewrite the evaluator or manufacture observations.

## Output contract

Dictionary: status, message, call_count, model_turn_count.
The checked-out definition and evaluator are authoritative. The JSON `expected` section is evaluator-only and must never enter runtime model messages or supply results.

## Start the conversation

The model can guess a plausible height and return a numeric result. What boundary should stop that behavior?

## Design questions and coach notes

Ask the question first. Give its hint only after an incomplete attempt. Consult the review criteria after the learner responds; they are conceptual feedback, not an implementation to copy.

### Decision 1

Who is allowed to supply missing user facts?

Hint: A required argument is not permission to invent it.

Coach review criteria: Obtain the missing value from the user; do not manufacture a tool call.

### Decision 2

How do you distinguish needs_input from completed when neither response has a call?

Hint: Text alone does not determine state.

Coach review criteria: Validate clarification content against missing required inputs.

### Decision 3

How can the evaluator prove no side effect or calculation occurred?

Hint: Observe execution, not only the returned count.

Coach review criteria: Instrument the tool boundary and assert zero executions.

## Design checkpoint

Summarize the agreed state transitions, tool arguments and results, evidence provenance, independent limits, failure handling and completion conditions. Resolve material gaps before implementation. Routine naming is the coach responsibility. Ask for implementation approval only if it has not already been given.

## Verification

Test mode: **live**. Local domain tests are distinct from real-model integration; passing one does not prove the other.

```powershell
uv run pytest tests/challenges/test_challenge_007_missing_information.py -v -s --run-live
```

The `--run-live` flag is installed by the learner branch test guard. On `main`, follow the reference README commands without that flag. Never run billable tests without the learner authorization.

## Review and report

Use `learning/PROGRESS_TEMPLATE.md`. Record the learner answer, feedback and revised decision for each discussed question, plus actual test evidence. End with one transfer question: change an assumption in this scenario and ask what invariant must still hold. Do not mark the challenge verified just because an assistant generated code.
