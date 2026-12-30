"""Generate an unsolved learner Git branch from a committed reference edition.

No model calls, dependency downloads, or pushes. Only tracked Git content enters
the worktree. Source checkout and ignored credentials/environments stay untouched.
"""

from __future__ import annotations

import argparse
import ast
import json
import subprocess
import tempfile
import textwrap
from pathlib import Path
from typing import Any, cast

RELEASE_PREFIX = "Generate learner edition from "
MARKER = ".learner-release.json"


def git(root: Path, *arguments: str) -> str:
    """Use argument arrays, never shell-interpolated commands."""
    process = subprocess.run(
        ["git", "-C", str(root), *arguments],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return process.stdout.strip()


def lessons(root: Path) -> list[dict[str, Any]]:
    """Refuse silently incomplete releases when a new challenge is added."""
    data = json.loads((root / "learning/curriculum.json").read_text(encoding="utf-8"))
    entries = cast(list[dict[str, Any]], data["lessons"])
    definitions = {
        p.relative_to(root).as_posix()
        for p in (root / "challenges").glob("[0-9]*.json")
    }
    if len({entry["number"] for entry in entries}) != len(entries):
        raise ValueError("Duplicate challenge numbers in curriculum")
    if (
        len(entries) != len(definitions)
        or {entry["definition"] for entry in entries} != definitions
    ):
        raise ValueError("Every challenge needs exactly one curriculum entry")
    solutions = {
        p.relative_to(root).as_posix()
        for p in (root / "src/agentic_code_bench/solutions").glob("challenge_*.py")
    }
    if {entry["solution"] for entry in entries} != solutions:
        raise ValueError("Every solution needs exactly one curriculum entry")
    for entry in entries:
        for key in ("definition", "solution", "test", "prompt"):
            path = (root / entry[key]).resolve()
            if not path.is_relative_to(root.resolve()) or not path.is_file():
                raise ValueError(f"Invalid or missing {key} for {entry['number']}")
    return entries


def scaffold(source: str, lesson: dict[str, Any], question: str) -> str:
    """Keep interfaces/imports/constants, replace every solution function body.

    Refuse unrecognized executable module constructs rather than accidentally
    publishing a new kind of solution implementation.
    """
    tree = ast.parse(source)
    functions = [node for node in tree.body if isinstance(node, ast.FunctionDef)]
    if not any(node.name == "solve" for node in functions):
        raise ValueError("Solution must expose solve()")
    docstring = (
        f"Challenge {lesson['number']}: {lesson['title']} (learner scaffold).\n\n"
        f"Question:\n{textwrap.fill(question, width=78)}\n\nLearning goals:\n"
        + "\n".join(lesson["goals"])
        + f"\n\nOutput contract:\n{lesson['output_contract']}\n\n"
        + f"Design guidance: {lesson['prompt']}\n"
        + "Only public inputs may reach the model; expected is evaluator-only."
    )
    body: list[ast.stmt] = [ast.Expr(value=ast.Constant(value=docstring))]
    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom, ast.Assign, ast.AnnAssign)):
            # Current module assignments are challenge paths and numeric limits.
            # Forbid lambda/comprehension/function payloads in future assignments.
            if isinstance(node, (ast.Assign, ast.AnnAssign)) and any(
                isinstance(
                    child,
                    (
                        ast.Lambda,
                        ast.ListComp,
                        ast.DictComp,
                        ast.SetComp,
                        ast.GeneratorExp,
                    ),
                )
                for child in ast.walk(node)
            ):
                raise ValueError("Executable assignment requires scaffold review")
            body.append(node)
        elif isinstance(node, ast.FunctionDef):
            if node.decorator_list:
                raise ValueError("Decorated solution functions require scaffold review")
            node.body = ast.parse(
                '"""Implement after the lesson design discussion."""\n'
                f"raise NotImplementedError('Challenge {lesson['number']}: "
                f"implement {node.name} after reviewing {lesson['prompt']}')"
            ).body
            body.append(node)
        elif isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
            continue  # Replace old explanatory/answer docstrings.
        elif (
            isinstance(node, ast.If)
            and ast.unparse(node.test) == "__name__ == '__main__'"
        ):
            continue  # No automatic live pytest invocation in an unfinished module.
        else:
            raise ValueError(f"Unsupported solution construct: {type(node).__name__}")
    tree.body = body
    ast.fix_missing_locations(tree)
    return "# ruff: noqa: F401\n" + ast.unparse(tree) + "\n"


LEARNER_TEST_GUARD = '''"""Opt in to real-model tests in the learner edition."""

import re

import pytest


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption("--run-live", action="store_true", default=False,
                     help="Allow billable real-model evaluations")


def pytest_configure(config: pytest.Config) -> None:
    config.addinivalue_line("markers", "live_agent: calls a real billable model")


def pytest_collection_modifyitems(
    config: pytest.Config, items: list[pytest.Item]
) -> None:
    for item in items:
        match = re.search(r"test_challenge_(\\d{3})_", item.nodeid)
        early_live = match is not None and 1 <= int(match.group(1)) <= 7
        live = (early_live or "live_agent" in item.name
                or item.get_closest_marker("live_agent"))
        if live and not config.getoption("--run-live"):
            item.add_marker(pytest.mark.skip(
                reason="Real-model test: opt in with --run-live"))
'''


def prepare(root: Path, source_sha: str) -> int:
    """Transform an isolated Git worktree only; never the reference checkout."""
    if not (root / ".git").is_file():
        raise ValueError(
            "Target must be an isolated Git worktree, not a normal checkout"
        )
    for relative in (
        "START_FROM_HERE.md",
        "AGENTS.md",
        "learning/COACH.md",
        "learning/GETTING_STARTED.md",
    ):
        if not (root / relative).is_file():
            raise ValueError(f"Missing learner startup instructions: {relative}")
    entries = lessons(root)
    # Compile all generated modules before writing any source file.
    generated: dict[Path, str] = {}
    for entry in entries:
        definition = json.loads(
            (root / entry["definition"]).read_text(encoding="utf-8")
        )
        question = "\n".join(message["content"] for message in definition["messages"])
        path = root / entry["solution"]
        code = scaffold(path.read_text(encoding="utf-8-sig"), entry, question)
        compile(code, str(path), "exec")
        generated[path] = code
    guard = root / "tests/conftest.py"
    if guard.exists():
        raise ValueError("Existing tests/conftest.py needs explicit guard integration")
    for path, code in generated.items():
        path.write_text(code, encoding="utf-8")
    (root / "README.md").write_text(
        (root / "learning/LEARNER_README.md").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    (root / "challenges/README.md").write_text(
        "# Learner challenges\n\n"
        "All solution modules are unfinished. Start with learning/README.md and "
        "the selected learning/challenges/ prompt. Core tools and evaluators "
        "are supplied. JSON messages and tools are public task inputs; expected "
        "is evaluator-only and must never drive runtime results.\n\n"
        "Use --run-live to opt in to billable tests. See the root README for "
        "setup, test modes and honest progress reporting.\n",
        encoding="utf-8",
    )
    (root / "code_helper.md").write_text(
        "# Coaching entry point\n\nStart with START_FROM_HERE.md for "
        "assistant-led setup. Then read learning/COACH.md, learning/README.md, "
        "and the selected learning/challenges/ prompt. Do not retrieve "
        "reference solutions to bypass a learner exercise.\n",
        encoding="utf-8",
    )
    guard.write_text(LEARNER_TEST_GUARD, encoding="utf-8")
    # Saved solved traces are reference artifacts, not starter material.
    trace = root / "challenge_003_response.json"
    if trace.exists():
        trace.unlink()
    (root / MARKER).write_text(
        json.dumps(
            {
                "format_version": 1,
                "source_commit": source_sha,
                "challenge_count": len(entries),
                "edition": "learner",
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return len(entries)


def publish(root: Path, source: str, branch: str, refresh: bool) -> str:
    """Create a generated commit and atomically advance only the requested ref."""
    if branch == source or branch in {"main", "master"}:
        raise ValueError("Learner branch must differ from the reference branch")
    git(root, "check-ref-format", "--branch", branch)
    source_sha = git(root, "rev-parse", "--verify", f"{source}^{{commit}}")
    tracked = git(root, "ls-tree", "-r", "--name-only", source_sha).splitlines()
    for filename in tracked:
        path = Path(filename)
        if (path.name.startswith(".env") and path.name != ".env.example") or any(
            part.startswith(".venv") or part in {"venv", ".uv-cache", ".learning"}
            for part in path.parts
        ):
            raise ValueError(
                "Remove tracked environment/private files before publishing"
            )
    if git(root, "status", "--porcelain"):
        raise ValueError("Commit source changes before publishing a learner release")
    if git(root, "rev-parse", "HEAD") != source_sha:
        raise ValueError("Run from the checked-out reference revision")
    old = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "--verify", f"refs/heads/{branch}"],
        capture_output=True,
        text=True,
        check=False,
    )
    old_sha = old.stdout.strip() if old.returncode == 0 else None
    if (
        f"branch refs/heads/{branch}\n"
        in git(root, "worktree", "list", "--porcelain") + "\n"
    ):
        raise ValueError("Learner branch is checked out; preserve that workspace")
    if old_sha:
        if not refresh:
            raise ValueError("Branch exists; use --refresh for a generated release")
        subject = git(root, "log", "-1", "--format=%s", old_sha)
        if not subject.startswith(RELEASE_PREFIX):
            raise ValueError(
                "Learner branch contains personal commits; use a new branch"
            )
        marker = json.loads(git(root, "show", f"{old_sha}:{MARKER}"))
        if marker.get("edition") != "learner":
            raise ValueError("Existing branch is not a generated learner edition")
    elif refresh:
        raise ValueError("Cannot refresh a branch that does not exist")
    with tempfile.TemporaryDirectory(prefix="agentic-learner-") as temporary:
        temporary_root = Path(temporary).resolve()
        worktree = temporary_root / "checkout"
        git(root, "worktree", "add", "--detach", str(worktree), source_sha)
        try:
            count = prepare(worktree, source_sha)
            git(worktree, "add", "--all")
            tree = git(worktree, "write-tree")
            parents = ["-p", source_sha]
            if old_sha and old_sha != source_sha:
                parents += ["-p", old_sha]
            commit = git(
                worktree,
                "commit-tree",
                tree,
                *parents,
                "-m",
                RELEASE_PREFIX + source_sha[:12],
            )
            # Compare-and-swap prevents replacing a ref changed during generation.
            git(
                root,
                "update-ref",
                f"refs/heads/{branch}",
                commit,
                old_sha or "0" * len(source_sha),
            )
            print(
                f"Created {branch}: {count} unsolved challenges from {source_sha[:12]}"
            )
            return commit
        finally:
            # Recursive removal is confined to our explicitly verified temp worktree.
            if worktree.resolve().parent != temporary_root:
                raise ValueError(
                    "Refusing cleanup outside the temporary release directory"
                )
            git(root, "worktree", "remove", "--force", str(worktree))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default="main")
    parser.add_argument("--branch", default="learner")
    parser.add_argument("--refresh", action="store_true")
    arguments = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    try:
        commit = publish(root, arguments.source, arguments.branch, arguments.refresh)
    except (ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Learner release refused: {error}\n")
    print(f"Learner commit: {commit}. Reference checkout unchanged. No push performed.")


if __name__ == "__main__":
    main()
