"""Offline learner navigation and explicit, per-challenge test execution.

This is repository tooling, not a shared agent runtime. It never supplies an
exercise answer, calls a model itself, or rewrites a learner's solution.
"""

import argparse
import importlib.util
import json
import subprocess
import sys
from pathlib import Path
from typing import Any, cast

from agentic_code_bench.config import (
    PROJECT_ROOT,
    api_key_configured,
    model_configured,
)


def curriculum(root: Path) -> list[dict[str, Any]]:
    path = root / "learning/curriculum.json"
    if not path.is_file():
        raise ValueError("Use a repository checkout and run uv sync --extra dev first")
    return cast(
        list[dict[str, Any]], json.loads(path.read_text(encoding="utf-8"))["lessons"]
    )


def lesson_for(root: Path, number: str) -> dict[str, Any]:
    try:
        normalized = f"{int(number):03d}"
    except ValueError as error:
        raise ValueError("Choose a challenge number, for example 001") from error
    for lesson in curriculum(root):
        if lesson["number"] == normalized:
            return lesson
    raise ValueError(f"Challenge {normalized} does not exist; run acb list")


def doctor(root: Path, live_config: bool = False) -> int:
    """Inspect local prerequisites only. Presence does not prove API access."""
    checks = [
        ("Python 3.12+", sys.version_info >= (3, 12)),
        ("Repository curriculum", (root / "learning/curriculum.json").is_file()),
        ("pytest installed", importlib.util.find_spec("pytest") is not None),
    ]
    for name, success in checks:
        print(f"{'OK' if success else 'MISSING'}: {name}")
    edition = "learner" if (root / ".learner-release.json").exists() else "reference"
    print(f"Edition: {edition}")
    for name, configured in (
        ("OPENAI_API_KEY", api_key_configured()),
        ("OPENAI_MODEL", model_configured()),
    ):
        status = "configured" if configured else "not set (needed for live tests)"
        print(f"{name}: {status}")
    print("No network request made. Credential values are never displayed.")
    print(
        "API access, model availability, billing and model behavior are not verified."
    )
    if live_config and not (api_key_configured() and model_configured()):
        print("Set both values in local .env or your shell before using --live.")
        return 1
    return 0 if all(success for _, success in checks) else 1


def show_lesson(root: Path, lesson: dict[str, Any]) -> None:
    print(f"Challenge {lesson['number']}: {lesson['title']}")
    print(f"\nScenario: {lesson['scenario']}\n")
    print("You will learn:")
    for goal in lesson["goals"]:
        print(f"  - {goal}")
    print(f"\nSolution to edit: {lesson['solution']}")
    print(f"Task and tool schemas: {lesson['definition']}")
    print(f"Output contract: {lesson['output_contract']}")
    print(f"\nOpening design question:\n{lesson['opening_question']}")
    print("\nPaste this into your coding assistant:")
    print(
        f"Read learning/COACH.md and {lesson['prompt']}. "
        "Explain the setup and ask one design question at a time. "
        "Wait for my attempt before hints or code."
    )
    print(
        "\nNo model called. You can also implement the exercise without an assistant."
    )
    mode = lesson["test_mode"]
    suffix = " --live" if mode == "live" else ""
    print(f"When ready: uv run acb check {lesson['number']}{suffix}")
    if mode in {"live", "mixed"}:
        print(
            "--live runs billable tests; ordinary setup and lesson navigation are free."
        )
    if (root / ".learner-release.json").exists():
        print("An initial NotImplementedError is expected until you implement solve().")


def check(root: Path, lesson: dict[str, Any], live: bool) -> int:
    """Run only one selected evaluator; never upgrade a local run to live."""
    mode = lesson["test_mode"]
    if mode == "live" and not live:
        print(
            "This challenge uses a real model. Re-run with --live only when ready "
            "for API charges. No tests or model calls started."
        )
        return 2
    if mode == "offline" and live:
        print(
            "This challenge has an offline evaluator. Omit --live. "
            "Passing it does not verify a real-model run."
        )
        return 2
    if live and doctor(root, live_config=True):
        return 1
    arguments = [sys.executable, "-m", "pytest", lesson["test"], "-v"]
    if mode == "mixed":
        arguments.extend(["-k", "live_agent" if live else "not live_agent"])
    if live:
        arguments.append("-s")
        if (root / ".learner-release.json").exists():
            arguments.append("--run-live")
        print("Running real-model tests. API usage may incur charges.", flush=True)
    else:
        print("Running local evaluator only; no live-agent cases selected.", flush=True)
    print("Command: " + subprocess.list2cmdline(arguments), flush=True)
    return subprocess.run(arguments, cwd=root, check=False).returncode


def create_report(root: Path, lesson: dict[str, Any]) -> int:
    destination = root / ".learning/progress" / f"{lesson['number']}.md"
    if not destination.resolve().is_relative_to(root.resolve()):
        raise ValueError("Progress destination must stay inside this checkout")
    template = (root / "learning/PROGRESS_TEMPLATE.md").read_text(encoding="utf-8")
    template = template.replace("Challenge NNN", f"Challenge {lesson['number']}", 1)
    destination.parent.mkdir(parents=True, exist_ok=True)
    try:
        with destination.open("x", encoding="utf-8") as file:
            file.write(template)
    except FileExistsError:
        relative = destination.relative_to(root)
        print(f"Report already exists: {relative}. Nothing overwritten.")
        return 1
    print(f"Created {destination.relative_to(root)} (private, ignored by Git).")
    print(
        "Fill it with your decisions and actual test evidence; no completion claimed."
    )
    return 0


def main(argv: list[str] | None = None, *, root: Path | None = None) -> int:
    parser = argparse.ArgumentParser(prog="acb", description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("list", help="List the learning path without calling a model")
    setup = subparsers.add_parser("doctor", help="Check local setup without API calls")
    setup.add_argument("--live-config", action="store_true")
    for command, help_text in (
        ("start", "Show one lesson and the opening design question"),
        ("check", "Run one evaluator; --live explicitly permits API charges"),
        (
            "report",
            "Create a private report template without overwriting existing notes",
        ),
    ):
        child = subparsers.add_parser(command, help=help_text)
        child.add_argument("number", help="Challenge number, for example 001")
        if command == "check":
            child.add_argument("--live", action="store_true")
    arguments = parser.parse_args(argv)
    root = (root or PROJECT_ROOT).resolve()
    try:
        if arguments.command == "doctor":
            return doctor(root, arguments.live_config)
        if arguments.command == "list":
            for lesson in curriculum(root):
                print(f"{lesson['number']}  {lesson['title']} [{lesson['test_mode']}]")
            return 0
        lesson = lesson_for(root, arguments.number)
        if arguments.command == "start":
            show_lesson(root, lesson)
            return 0
        if arguments.command == "check":
            return check(root, lesson, arguments.live)
        return create_report(root, lesson)
    except (ValueError, OSError, KeyError) as error:
        print(f"Setup error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
