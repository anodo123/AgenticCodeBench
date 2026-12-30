# Challenge 005: Agent Loop

Read `learning/COACH.md` first. Ask one design question at a time; do not dump this question bank or coach notes on the learner.

## Scenario

Perform an ordered chain of arithmetic operations, then obtain a valid final response.

## What the learner should learn

- Replace fixed response variables with a bounded loop.
- Maintain response chaining and execution evidence.
- Validate completion separately from absence of a call.

## Setup and boundaries

Definition: `challenges/005_agent_loop.json`. Solution: `src/agentic_code_bench/solutions/challenge_005_agent_loop.py`.
Evaluator: `tests/challenges/test_challenge_005_agent_loop.py`. Provided environment: `core/model.py; core/tools.py`.
The core tools and local service simulations are supplied fixtures. The exercise is to implement independent orchestration. Inspect their contracts; do not rewrite the evaluator or manufacture observations.

## Output contract

Dictionary: steps, result, call_count, model_turn_count.
The checked-out definition and evaluator are authoritative. The JSON `expected` section is evaluator-only and must never enter runtime model messages or supply results.

## Start the conversation

The model stops calling tools after the first operation. Is that successful completion or a malformed early stop?

## Design questions and coach notes

Ask the question first. Give its hint only after an incomplete attempt. Consult the review criteria after the learner responds; they are conceptual feedback, not an implementation to copy.

### Decision 1

What application-owned state proves completion instead of trusting final prose?

Hint: Compare completed work against task invariants.

Coach review criteria: Validate executed operations and dependencies before accepting completion.

### Decision 2

Why does limiting tool calls fail to bound an agent that keeps emitting text?

Hint: Model turns and execution attempts consume different resources.

Coach review criteria: Use independent model-turn and tool-call bounds.

### Decision 3

What must carry forward after every tool execution?

Hint: The next decision needs evidence and context.

Coach review criteria: Keep actual result, matching call_id, response chain and truthful counters.

## Design checkpoint

Summarize the agreed state transitions, tool arguments and results, evidence provenance, independent limits, failure handling and completion conditions. Resolve material gaps before implementation. Routine naming is the coach responsibility. Ask for implementation approval only if it has not already been given.

## Verification

Test mode: **live**. Install with `uv sync --locked --extra dev`.
Use the same selected-challenge command in either edition:

```sh
uv run acb check 005 --live
```

`--live` explicitly permits billable API calls and displays evaluator output.
Set local `OPENAI_API_KEY` and `OPENAI_MODEL` first. Without that flag, mixed
challenges select local cases only; early live-only challenges refuse to run.
Offline/scripted tests do not establish real-model behavior. Read
`learning/GETTING_STARTED.md` for setup and expected initial stub failures.
Never run billable tests without the learner's authorization.

## Review and report

Use `learning/PROGRESS_TEMPLATE.md`. Record the learner answer, feedback and revised decision for each discussed question, plus actual test evidence. End with one transfer question: change an assumption in this scenario and ask what invariant must still hold. Do not mark the challenge verified just because an assistant generated code.
