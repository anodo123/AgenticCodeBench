# Challenge 014: Multi-Cause Incident Diagnosis

Read `learning/COACH.md` first. Ask one design question at a time; do not dump this question bank or coach notes on the learner.

## Scenario

Investigate competing incident hypotheses, perform one approved remediation and verify remaining symptoms.

## What the learner should learn

- Reject weak correlation using matched evidence.
- Gate sensitive diagnostics and actions deterministically.
- Reopen hypotheses after partial recovery.

## Setup and boundaries

Definition: `challenges/014_multi_cause_incident_diagnosis.json`. Solution: `src/agentic_code_bench/solutions/challenge_014_multi_cause_incident_diagnosis.py`.
Evaluator: `tests/challenges/test_challenge_014_multi_cause_incident_diagnosis.py`. Provided environment: `core/incident_tools.py`.
The core tools and local service simulations are supplied fixtures. The exercise is to implement independent orchestration. Inspect their contracts; do not rewrite the evaluator or manufacture observations.

## Output contract

Dictionary: incident/snapshot, hypothesis evidence, authorization, recovery, state history and counts.
The checked-out definition and evaluator are authoritative. The JSON `expected` section is evaluator-only and must never enter runtime model messages or supply results.

## Start the conversation

A remediation succeeds and database latency recovers, but checkout/API failures remain. What state transition is justified?

## Design questions and coach notes

Ask the question first. Give its hint only after an incomplete attempt. Consult the review criteria after the learner responds; they are conceptual feedback, not an implementation to copy.

### Decision 1

What makes deployment timing weaker evidence than a matched cohort comparison?

Hint: Versions can share an incident without causing it.

Coach review criteria: Compare equivalent cohorts and windows before attributing causation.

### Decision 2

Which immutable fields must bind human approval to one allowed action?

Hint: An approval cannot authorize a neighboring action or snapshot.

Coach review criteria: Bind incident, snapshot, observation, exact action, decision and expiry.

### Decision 3

What evidence distinguishes action completion, subsystem recovery and incident resolution?

Hint: Measure effects independently across sustained windows.

Coach review criteria: Verify both subsystem and user-facing symptoms; reopen investigation after partial recovery.

### Decision 4

When should diagnosis escalate instead of inventing another local remediation?

Hint: Supported causes do not create authorization.

Coach review criteria: Escalate remaining evidence-backed issues beyond available capabilities or approval.

## Design checkpoint

Summarize the agreed state transitions, tool arguments and results, evidence provenance, independent limits, failure handling and completion conditions. Resolve material gaps before implementation. Routine naming is the coach responsibility. Ask for implementation approval only if it has not already been given.

## Verification

Test mode: **mixed**. Install with `uv sync --locked --extra dev`.
Use the same selected-challenge command in either edition:

```sh
uv run acb check 014
uv run acb check 014 --live
```

`--live` explicitly permits billable API calls and displays evaluator output.
Set local `OPENAI_API_KEY` and `OPENAI_MODEL` first. Without that flag, mixed
challenges select local cases only; early live-only challenges refuse to run.
Offline/scripted tests do not establish real-model behavior. Read
`learning/GETTING_STARTED.md` for setup and expected initial stub failures.
Never run billable tests without the learner's authorization.

## Review and report

Use `learning/PROGRESS_TEMPLATE.md`. Record the learner answer, feedback and revised decision for each discussed question, plus actual test evidence. End with one transfer question: change an assumption in this scenario and ask what invariant must still hold. Do not mark the challenge verified just because an assistant generated code.
