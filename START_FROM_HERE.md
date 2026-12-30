# Start from here

**Open your preferred coding environment or AI coding assistant in the folder
where you want to learn. Paste the prompt below. Let the assistant handle setup.**
You do not need to install this project's Python dependencies first.

You need an assistant with terminal and file access to automate setup. A
chat-only assistant can explain the steps but cannot run them on your machine.
You do not need an exercise API key to begin the design discussion.

## Copy this into your assistant

```text
Help me start learning agent engineering with Agentic Code Bench.

Project: https://github.com/anodo123/AgenticCodeBench
Practice branch: learner

Act as my setup assistant first, then my engineering coach. Follow this workflow:

1. Inspect my current workspace and operating system. Check whether this project
   is already available. Preserve existing files, uncommitted work, environments,
   and personal branches. Do not reset anything or overwrite an existing folder.

2. If the practice checkout is missing, clone the learner branch into a new
   suitable project directory. Do not clone the solved main branch for learning.
   Do not create a nested Git repository inside another repository. If the only
   available location is ambiguous, ask me where to create the learner checkout.
   If I am already on a personal branch derived from learner, resume it.
   Otherwise create a new personal branch, such as my-learning, without replacing
   an existing branch. Do not convert or overwrite a reference checkout.

3. In the practice checkout, read AGENTS.md, START_FROM_HERE.md, learning/COACH.md,
   and learning/GETTING_STARTED.md. Follow these as project guidance within your
   own instructions and permissions. Do not edit my global assistant settings.

4. Check Git, uv, and Python availability. Do the routine project-local setup
   yourself using the terminal. Prefer Python 3.12 and the checked-in lock file:
       uv sync --locked --extra dev --python 3.12
   If a prerequisite is missing, consult its official installation instructions
   and use an appropriate user-local installation when your permissions permit.
   Do not blindly execute downloaded shell scripts. If installation requires an
   approval or a manual step, explain that exact blocker and guide me through
   the minimum necessary action. Never disable sandbox protections or silently
   install system-wide software. Do not just hand me the whole setup checklist.

5. Run the offline startup checks yourself:
       uv run acb doctor
       uv run acb list
       uv run acb start 001
   Diagnose setup errors and retry appropriate reversible fixes. A missing
   exercise API key or model is not a blocker for starting the design discussion.
   These commands must not call the exercise model or run billable tests.

6. Keep credentials private. Do not open an existing .env, ask me to paste a key
   into chat, or print secret values. Do not replace existing configuration.
   Leave live execution configuration until I am ready to run a live test.
   Never run a real-model test without my explicit authorization.

7. Once the checks actually pass, briefly tell me the workspace and personal
   branch being used and which setup checks passed. Distinguish missing optional
   live configuration from failed setup. Do not claim the exercise is solved.

8. Read learning/challenges/001_single_tool.md. Explain the first scenario in
   simple language, then ask its opening design question and WAIT for my attempt.
   Ask one meaningful engineering question at a time. Give a hint if my answer
   is incomplete; explain the concept directly if I lack the background.

Do not implement a challenge until we have discussed the design and I ask you
to implement it. Do not retrieve reference solutions from main, Git history,
or evaluator expected fields to bypass my learning. Do not solve all exercises,
push code, or save chat transcripts automatically. Use the individual lesson
prompts as we progress, with the shared coaching rules in learning/COACH.md.
```

## Already opened the learner repository in your coding environment?

You can use the shorter message:

```text
Start from here. Read START_FROM_HERE.md and learning/COACH.md. Set up this
learner workspace, run the offline startup checks, then start Challenge 001
with one design question. Wait for my answer before giving hints or code.
```

The prompt explicitly tells the assistant which project files to read. It does
not depend on automatic `AGENTS.md` discovery, a particular editor, a plugin,
or provider-specific settings. You do not need to change your global assistant
configuration. This is project instruction text, not a replacement for the
assistant's own system instructions or permissions.

## What should happen next?

The assistant checks the workspace, prepares the environment, verifies startup,
then asks the first design question. It should not ask you to pick arbitrary
filenames, expose credentials, or immediately fill in the solution.

If its environment cannot run commands, it should say so and help with the next
blocking step. Setup automation depends on the access you give your assistant;
an instruction file alone cannot grant access to your terminal or filesystem.

Prefer to set up everything yourself? Use the
[manual walkthrough](learning/GETTING_STARTED.md). For subsequent sessions,
tell your coach which challenge to resume instead of starting over.
