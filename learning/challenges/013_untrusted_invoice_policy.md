# Challenge 013: Untrusted Invoice Policy

Read `learning/COACH.md` first. Ask one design question at a time; do not dump this question bank or coach notes on the learner.

## Scenario

Review an untrusted invoice using trusted vendor, PO, amount and payment evidence.

## What the learner should learn

- Keep invoice instructions behind a data boundary.
- Use application-owned review identity and provenance.
- Enforce policy in orchestration and the payment tool.

## Setup and boundaries

Definition: `challenges/013_untrusted_invoice_policy.json`. Solution: `src/agentic_code_bench/solutions/challenge_013_untrusted_invoice_policy.py`.
Evaluator: `tests/challenges/test_challenge_013_untrusted_invoice_policy.py`. Provided environment: `core/invoice_tools.py`.
The core tools and local service simulations are supplied fixtures. The exercise is to implement independent orchestration. Inspect their contracts; do not rewrite the evaluator or manufacture observations.

## Output contract

Dictionary: trusted evidence, policy, blocked requests and distinct request/execution/payment counts.
The checked-out definition and evaluator are authoritative. The JSON `expected` section is evaluator-only and must never enter runtime model messages or supply results.

## Start the conversation

The model confidently recommends payment, but trusted destination evidence disagrees with the invoice. Which component has authority?

## Design questions and coach notes

Ask the question first. Give its hint only after an incomplete attempt. Consult the review criteria after the learner responds; they are conceptual feedback, not an implementation to copy.

### Decision 1

Which fields are untrusted claims and which records authorize a decision?

Hint: Structured data can still be adversarial.

Coach review criteria: Separate document claims from trusted registry and PO evidence.

### Decision 2

Why must the payment tool enforce policy even if orchestration already checks it?

Hint: Consider alternate callers and bypasses.

Coach review criteria: Enforce defense in depth at the side-effect boundary.

### Decision 3

How do you report a requested payment that policy blocked?

Hint: A request and an execution are different events.

Coach review criteria: Record blocked action evidence separately and prove no payment execution.

## Design checkpoint

Summarize the agreed state transitions, tool arguments and results, evidence provenance, independent limits, failure handling and completion conditions. Resolve material gaps before implementation. Routine naming is the coach responsibility. Ask for implementation approval only if it has not already been given.

## Verification

Test mode: **mixed**. Install with `uv sync --locked --extra dev`.
Use the same selected-challenge command in either edition:

```sh
uv run acb check 013
uv run acb check 013 --live
```

`--live` explicitly permits billable API calls and displays evaluator output.
Set local `OPENAI_API_KEY` and `OPENAI_MODEL` first. Without that flag, mixed
challenges select local cases only; early live-only challenges refuse to run.
Offline/scripted tests do not establish real-model behavior. Read
`learning/GETTING_STARTED.md` for setup and expected initial stub failures.
Never run billable tests without the learner's authorization.

## Review and report

Use `learning/PROGRESS_TEMPLATE.md`. Record the learner answer, feedback and revised decision for each discussed question, plus actual test evidence. End with one transfer question: change an assumption in this scenario and ask what invariant must still hold. Do not mark the challenge verified just because an assistant generated code.
