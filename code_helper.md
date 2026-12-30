# Agentic Code Bench session entry point

For an assistant-led learner start, read `START_FROM_HERE.md` first. It covers
workspace setup before the first coaching question, without needing manual
dependency setup or exercise credentials in advance.

This repository now has two editions:

- `main`: solved reference implementations and authoritative challenge tooling.
- `learner`: generated unfinished solution modules and guided learning materials.

Read `AGENTS.md`, `README.md`, and `learning/README.md` in the current checkout.
For a coaching session, read `learning/COACH.md` and the selected prompt under
`learning/challenges/`. Start with one design question and wait for the learner.
For repository maintenance, follow the current user request and preserve tests.

Challenges 001-015 exist. Later challenges remain roadmap items. Do not assume
an absolute workspace path, Git state, credentials, model access, or old test
results from a prior session. Inspect actual files and report verification honestly.
Never print or commit `.env`; never use evaluation answers to construct runtime
behavior. Keep local simulation checks distinct from real-model evaluations.
