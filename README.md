# Agentic Code Bench: learner edition

Learn agent engineering through 15 progressively harder Python challenges.
Start with one tool call, then build toward safe, evidence-based workflows.
**All solution modules in this edition are unfinished.** Tools and evaluators
are supplied. This is an early-access learning project, not a certification.

## Start from here

**Let your coding assistant set up the project for you.** Open your preferred
coding environment with an AI assistant, file access and terminal access in the
folder where you want to learn, and paste:

```text
Help me start Agentic Code Bench. Fetch and follow the setup and coaching prompt:
https://raw.githubusercontent.com/anodo123/AgenticCodeBench/learner/START_FROM_HERE.md

Prepare a safe learner checkout and personal branch, set up the local environment,
and run the offline startup checks. Then explain Challenge 001 and ask its first
design question. Wait for my attempt; do not implement the solution yet. Do not
run billable tests or ask me to paste credentials into chat.
```

[Open the full Start from here prompt](START_FROM_HERE.md) if your assistant
cannot open links; copy its full prompt into the chat instead. You do not need
to run the project's terminal setup commands before using it.

**Already opened this repository in your coding environment?** Paste:

```text
Start from here. Read START_FROM_HERE.md, set up this learner workspace,
then start Challenge 001 with one design question and wait for my answer.
```

The assistant should check the environment, do routine setup, and only ask you
for steps it cannot perform with its current access. It must preserve existing
work. The prompt explicitly names the project instructions and coaching files;
it does not depend on any particular editor or automatic instruction loading.
A chat-only assistant can guide setup but cannot execute commands on your machine.

No exercise API key is needed to begin. Live execution comes later, with your
explicit approval and private local configuration.

Prefer doing the setup yourself? Use the
[manual walkthrough](learning/GETTING_STARTED.md).

## Your learning loop

1. Read the scenario and explain your design.
2. Discuss one consequential question at a time with your assistant, or work alone.
3. Implement the agreed design in the selected solution module.
4. Run its evaluator and inspect real execution evidence.
5. Record what you learned and try a changed-assumption question.

`uv run acb start 001` prints the coaching prompt to paste into any coding
assistant. The shared prompt asks for attempts before hints and avoids revealing
implementation answers. You can also write the code yourself without an assistant.

| Command | Purpose |
| --- | --- |
| `uv run acb list` | See all lessons and test modes |
| `uv run acb doctor` | Check local setup without model calls |
| `uv run acb start 001` | Open the first lesson and design question |
| `uv run acb check 008` | Run a selected local evaluator |
| `uv run acb check 001 --live` | Explicitly run billable real-model tests |
| `uv run acb report 001` | Create private notes without overwriting existing work |

## What is provided

- `challenges/`: public tasks, tool schemas and evaluator-only fixtures.
- `src/agentic_code_bench/core/`: working tools and local service simulations.
- `src/agentic_code_bench/solutions/`: importable stubs preserving public interfaces.
- `tests/challenges/`: behavior evaluators; don't weaken them to pass an exercise.
- `learning/`: [curriculum](learning/README.md), coaching prompts and report template.

An initial `NotImplementedError` is expected. It does not mean setup failed.
Never derive runtime results from the JSON `expected` answer key.

For live tests, configure your own `OPENAI_API_KEY` and `OPENAI_MODEL` locally.
The client uses Responses function calling. Choose a model your API account can
access; access and behavior are not guaranteed by this project. `--live` permits
API charges. Credentials are not needed for navigation or local tooling checks.

```sh
uv run pytest tests/learning tests/unit -q
uv run pytest --collect-only -q
```

Both commands above run without model calls. Unfinished exercise tests are
expected to fail until you solve them. Local scripted model tests do not prove
live behavior. The [walkthrough](learning/GETTING_STARTED.md) explains the modes.

Reference solutions remain public on `main` and in Git history; this is guided
practice, not a hidden-answer exam. Do not merge the stubs into `main`.

## Feedback and contribution

Use the learner-problem issue template for unclear setup or evaluator behavior.
Share the challenge, exact command and redacted output, never `.env` or keys.
See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

This branch is generated from a committed reference revision recorded in
`.learner-release.json`. Maintainers refresh the starter, not your personal
branch. Credentials, environments, logs and `.learning` notes are excluded.

MIT licensed; see [LICENSE](LICENSE).
