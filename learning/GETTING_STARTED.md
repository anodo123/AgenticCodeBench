# From a fresh clone to your first agent

**Want your coding assistant to do setup for you?** Use [Start from here](../START_FROM_HERE.md).
Paste that prompt into your assistant before running any commands below. It
instructs the assistant to inspect the workspace, prepare the environment, run
offline checks, and begin Challenge 001 without immediately giving the solution.
The rest of this page is the manual alternative and setup reference.

You need basic Python: functions, dictionaries, exceptions and loops. You do not
need an agent framework or prior experience with tool calling. The first seven
exercises introduce the building blocks; later exercises add failure and policy.

## 1. Get the practice edition

Install [Git](https://git-scm.com/downloads) and
[uv](https://docs.astral.sh/uv/getting-started/installation/). Open a terminal:

```sh
git clone --branch learner https://github.com/anodo123/AgenticCodeBench.git
cd AgenticCodeBench
git switch -c my-learning
uv sync --locked --extra dev --python 3.12
uv run acb doctor
```

These commands work in PowerShell, macOS terminals and Linux shells. uv creates
an isolated local environment; do not copy someone else's `.venv`. The project
uses Python 3.12+, and the command above selects 3.12 for reproducibility.
Installation downloads dependencies. None of these commands calls a model.

Your private `my-learning` branch keeps your answers separate from the generated
starter. If you want to publish your own work, fork the repository on GitHub and
use your fork as the destination. Do not submit private notes or credentials.

If you already cloned the reference branch, run `git fetch origin`,
`git switch learner`, then create your personal branch. Commit existing personal
work before changing branches; do not reset it to get a clean exercise.

## 2. Start without spending tokens

```sh
uv run acb list
uv run acb start 001
```

`start` shows the scenario, learning goals, file to edit, output contract and
one opening design question. It does not call a model or reveal the answer.

Use the coaching text it prints in your coding assistant. A shorter version:

> Read learning/COACH.md and learning/challenges/001_single_tool.md. Explain the
> setup and ask me one design question. Wait for my attempt before hints or code.

Your coding assistant is the **coach**. The Python agent you implement is the
**exercise**. The coach can be any assistant able to read files or pasted text;
the supplied exercise client uses OpenAI's Responses API.

If you prefer to work without an assistant, read the lesson scenario and public
task definition, write down your design, then implement the selected solution.

## 3. Understand the pieces

- A **tool schema** describes a function available to the exercise model.
- A **function call** is the model's request to use that tool.
- **Orchestration** is your Python code that validates, executes and records it.
- **Evidence** is the actual observed result, not a plausible answer in prose.
- The **evaluator** checks behavior; it must not supply runtime answers.

For Challenge 001, inspect:

```text
challenges/001_single_tool.json
src/agentic_code_bench/core/tools.py
src/agentic_code_bench/solutions/challenge_001_single_tool.py
tests/challenges/test_challenge_001_single_tool.py
```

The solution is intentionally unfinished and raises `NotImplementedError`.
Discuss who chooses the tool, who executes it, and what proves execution. Then
write the code yourself, or ask your coach to implement the agreed design.
Keep core tool fixtures and evaluators intact. Do not copy evaluation `expected`
values into code or model messages.

## 4. Configure live execution when ready

Create a local `.env` file from `.env.example`. In PowerShell:

```powershell
Copy-Item .env.example .env
```

On macOS/Linux:

```sh
cp .env.example .env
```

Skip the copy if `.env` already exists; keep your existing settings. Fill in
`OPENAI_API_KEY` and `OPENAI_MODEL` in your editor. Never paste credentials into
the coaching chat, a GitHub issue, screenshots or tracked source files.

Choose a model ID available to **your API account** that supports Responses
function calling. Consult the [official model catalog](https://developers.openai.com/api/docs/models)
and [function-calling guide](https://developers.openai.com/api/docs/guides/function-calling).
The project does not assume everyone can access the author's model. There is
no guaranteed live pass across models: inspect behavior and diagnose failures.

The selection order is an explicit `solve(model="...")` argument, then
`OPENAI_MODEL`, then the historical reference default for compatibility.
The learner CLI requires an explicit configured model before billable tests.
Shell variables take precedence over `.env`. Configuration loads only from
this checkout's `.env`; it does not search parent directories.

```sh
uv run acb doctor --live-config
```

This checks local configuration presence, **not** the validity of the key,
account billing, model access, or API connectivity. It makes no network request.

## 5. Verify the selected exercise

After implementing Challenge 001, explicitly opt in to a billable test:

```sh
uv run acb check 001 --live
```

This runs the real configured model and displays the evaluator output. `--live`
can incur API charges. The CLI never switches a local run to live automatically.
Inspect debug evidence, rather than accepting a correct-looking final number.

For challenges with offline evaluators:

```sh
uv run acb check 008
```

For mixed challenges, choose local tests or real-agent tests separately:

```sh
uv run acb check 015
uv run acb check 015 --live
```

Unfinished solution tests should fail. Do not run the full exercise suite and
expect all challenges to pass before you have implemented them. To check only
the supplied navigation and release tooling, without solving anything:

```sh
uv run pytest tests/learning tests/unit -q
uv run pytest --collect-only -q
```

Neither command calls a real model. Collection proves test discovery, not
correctness of a solution. Local scripted model tests are not live-agent proof.

## 6. Record learning and continue

```sh
uv run acb report 001
git status
```

The first command creates `.learning/progress/001.md` without overwriting existing
notes. Fill it with your answers, feedback, revised decisions, test commands and
actual evidence. It does not mark you as verified or record chat transcripts.
The `.learning` directory is ignored; deliberately choose what to share publicly.

Explain the design back to your coach and answer one changed-assumption question.
Then commit your solution on your own branch and start Challenge 002 when ready.

## Troubleshooting

| Symptom | What to do |
| --- | --- |
| `uv` not found | Install uv from the official installation guide linked above; reopen the terminal. |
| `acb` not found | Run `uv sync --locked --extra dev`, then use `uv run acb`, not a global command. |
| Missing pytest | Install the `dev` extra with the sync command above. |
| Wrong Python or broken copied environment | Select Python 3.12 with `uv sync --python 3.12 --extra dev`; use a fresh environment. |
| `NotImplementedError` | Expected until the selected solution is implemented. It is not a provider failure. |
| Real-model tests skipped | Known live cases need `--run-live` with raw pytest; `acb check NNN --live` supplies it on the learner edition. |
| Missing live configuration | Set both local values, then run `acb doctor --live-config`. Do not share the key. |
| Authentication or model-access error | Check the key, billing and selected model in your provider account. Doctor does not validate them. |
| A valid-looking answer fails | Inspect tool execution, response chaining, exact types, state and evidenceâ€”not just final prose. |
| Need help | Use the learner-problem issue template with redacted output and a reproducible command. |
