# Challenge 009: Tool Failure Recovery

Read `learning/COACH.md` first. Ask one design question at a time; do not dump this question bank or coach notes on the learner.

## Scenario

Recover an order lookup from a transient timeout, then use its returned tracking identifier.

## What the learner should learn

- Distinguish transient and permanent failures.
- Bind retries to the original arguments.
- Keep retry state for the whole investigation.

## Setup and boundaries

Definition: `challenges/009_tool_failure_recovery.json`. Solution: `src/agentic_code_bench/solutions/challenge_009_tool_failure_recovery.py`.
Evaluator: `tests/challenges/test_challenge_009_tool_failure_recovery.py`. Provided environment: `core/order_tools.py`.
The core tools and local service simulations are supplied fixtures. The exercise is to implement independent orchestration. Inspect their contracts; do not rewrite the evaluator or manufacture observations.

## Output contract

Dictionary: status, message, every attempted step, result, call_count, model_turn_count.
The checked-out definition and evaluator are authoritative. The JSON `expected` section is evaluator-only and must never enter runtime model messages or supply results.

## Start the conversation

The retry budget is reset whenever a new tool registry is created. What happens if you create that registry inside every model turn?

## Design questions and coach notes

Ask the question first. Give its hint only after an incomplete attempt. Consult the review criteria after the learner responds; they are conceptual feedback, not an implementation to copy.

### Decision 1

Which failures authorize a retry and which must stop immediately?

Hint: A timeout and not-found mean different things.

Coach review criteria: Retry only allowed transient failures within limits; preserve permanent outcomes.

### Decision 2

May a retry change order_id after the original timeout?

Hint: A different request is not the same retry.

Coach review criteria: Bind retry policy to original identity and arguments.

### Decision 3

What authorizes the carrier lookup argument?

Hint: Only one source has observed the tracking identifier.

Coach review criteria: Use the successful order result; block invented dependent identifiers.

## Design checkpoint

Summarize the agreed state transitions, tool arguments and results, evidence provenance, independent limits, failure handling and completion conditions. Resolve material gaps before implementation. Routine naming is the coach responsibility. Ask for implementation approval only if it has not already been given.

## Verification

Test mode: **offline**. Local domain tests are distinct from real-model integration; passing one does not prove the other.

```powershell
uv run pytest tests/challenges/test_challenge_009_tool_failure_recovery.py -v -s
```

The `--run-live` flag is installed by the learner branch test guard. On `main`, follow the reference README commands without that flag. Never run billable tests without the learner authorization.

## Review and report

Use `learning/PROGRESS_TEMPLATE.md`. Record the learner answer, feedback and revised decision for each discussed question, plus actual test evidence. End with one transfer question: change an assumption in this scenario and ask what invariant must still hold. Do not mark the challenge verified just because an assistant generated code.
