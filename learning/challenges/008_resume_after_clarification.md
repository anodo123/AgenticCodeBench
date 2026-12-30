# Challenge 008: Resume After Clarification

Read `learning/COACH.md` first. Ask one design question at a time; do not dump this question bank or coach notes on the learner.

## Scenario

Ask for missing height, calculate area, then ask for waste percentage and calculate material needs.

## What the learner should learn

- Resume the same bounded conversation after user replies.
- Handle interleaved clarification and execution.
- Reject premature or malformed completion.

## Setup and boundaries

Definition: `challenges/008_resume_after_clarification.json`. Solution: `src/agentic_code_bench/solutions/challenge_008_resume_after_clarification.py`.
Evaluator: `tests/challenges/test_challenge_008_resume_after_clarification.py`. Provided environment: `core/tools.py; core/model.py`.
The core tools and local service simulations are supplied fixtures. The exercise is to implement independent orchestration. Inspect their contracts; do not rewrite the evaluator or manufacture observations.

## Output contract

Dictionary: status, message, steps, clarifications, result, counts and previous_response_id.
The checked-out definition and evaluator are authoritative. The JSON `expected` section is evaluator-only and must never enter runtime model messages or supply results.

## Start the conversation

A user question arrives after one tool has already executed. Why does a design with all questions first and all tools second break?

## Design questions and coach notes

Ask the question first. Give its hint only after an incomplete attempt. Consult the review criteria after the learner responds; they are conceptual feedback, not an implementation to copy.

### Decision 1

What state survives user clarification, and what should a reply be allowed to change?

Hint: Separate conversation from authoritative observations.

Coach review criteria: Preserve response chain and execution evidence; bind user replies to requested facts.

### Decision 2

How should interrupted input differ from a model asking another question?

Hint: Failure to receive input is not a supplied value.

Coach review criteria: Stop honestly without fabricating a reply or performing dependent work.

### Decision 3

What bounds prevent an endless clarification cycle?

Hint: A zero-tool loop can still run forever.

Coach review criteria: Bound model turns and execution separately; validate each status transition.

## Design checkpoint

Summarize the agreed state transitions, tool arguments and results, evidence provenance, independent limits, failure handling and completion conditions. Resolve material gaps before implementation. Routine naming is the coach responsibility. Ask for implementation approval only if it has not already been given.

## Verification

Test mode: **offline**. Install with `uv sync --locked --extra dev`.
Use the same selected-challenge command in either edition:

```sh
uv run acb check 008
```

`--live` explicitly permits billable API calls and displays evaluator output.
Set local `OPENAI_API_KEY` and `OPENAI_MODEL` first. Without that flag, mixed
challenges select local cases only; early live-only challenges refuse to run.
Offline/scripted tests do not establish real-model behavior. Read
`learning/GETTING_STARTED.md` for setup and expected initial stub failures.
Never run billable tests without the learner's authorization.

## Review and report

Use `learning/PROGRESS_TEMPLATE.md`. Record the learner answer, feedback and revised decision for each discussed question, plus actual test evidence. End with one transfer question: change an assumption in this scenario and ask what invariant must still hold. Do not mark the challenge verified just because an assistant generated code.
