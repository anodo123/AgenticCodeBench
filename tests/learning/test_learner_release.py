"""Verify branch generation and unsolved interfaces without real-model calls."""

import ast
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest
from scripts.learner_release import (
    LEARNER_TEST_GUARD,
    MARKER,
    git,
    lessons,
    prepare,
    publish,
    scaffold,
)

ROOT = Path(__file__).resolve().parents[2]


def test_curriculum_covers_every_existing_challenge() -> None:
    entries = lessons(ROOT)
    assert len(entries) >= 15
    for entry in entries:
        assert len(entry["design_questions"]) >= 3
        assert entry["opening_question"]
        text = (ROOT / entry["prompt"]).read_text(encoding="utf-8")
        assert entry["opening_question"] in text
        assert "expected" in text
        assert "report" in text.lower()


@pytest.mark.parametrize("entry", lessons(ROOT), ids=lambda entry: entry["number"])
def test_all_scaffolds_preserve_interfaces_and_execute_no_model(
    entry: dict[str, Any],
) -> None:
    path = ROOT / entry["solution"]
    source = path.read_text(encoding="utf-8-sig")
    # A learner checkout already has stubs; this still validates their contract.
    generated = scaffold(source, entry, entry["scenario"])
    original_tree = ast.parse(source)
    generated_tree = ast.parse(generated)

    def signatures(tree: ast.Module) -> dict[str, str]:
        return {
            node.name: ast.dump(node.args)
            for node in tree.body
            if isinstance(node, ast.FunctionDef)
        }

    assert signatures(original_tree) == signatures(generated_tree)
    for node in generated_tree.body:
        if isinstance(node, ast.FunctionDef):
            assert len(node.body) == 2
            assert isinstance(node.body[-1], ast.Raise)
            assert "NotImplementedError" in ast.unparse(node.body[-1])
    namespace: dict[str, Any] = {"__file__": str(path), "__name__": "learner_scaffold"}
    exec(compile(generated, str(path), "exec"), namespace)
    with pytest.raises(NotImplementedError, match=f"Challenge {entry['number']}"):
        namespace["solve"]()


def test_prepare_refuses_to_modify_reference_checkout() -> None:
    if (ROOT / ".git").is_dir():
        with pytest.raises(ValueError, match="isolated Git worktree"):
            prepare(ROOT, "unused")


def test_unknown_solution_construct_fails_closed() -> None:
    entry = lessons(ROOT)[0]
    with pytest.raises(ValueError, match="Unsupported solution construct"):
        scaffold(
            "class HiddenAnswer:\n    pass\ndef solve():\n    pass\n", entry, "task"
        )


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    """Small real Git repository; no copies of local credentials or environments."""
    root = tmp_path / "release-repo"
    root.mkdir()
    git(root, "init", "-b", "main")
    git(root, "config", "user.name", "Release Test")
    git(root, "config", "user.email", "release-test@example.invalid")
    entry = lessons(ROOT)[0]
    for relative in (
        entry["definition"],
        entry["solution"],
        entry["test"],
        entry["prompt"],
        "learning/LEARNER_README.md",
        "START_FROM_HERE.md",
        "AGENTS.md",
        "learning/COACH.md",
        "learning/GETTING_STARTED.md",
    ):
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / relative, target)
    (root / "learning/curriculum.json").write_text(
        json.dumps({"version": 1, "lessons": [entry]}), encoding="utf-8"
    )
    (root / "README.md").write_text("Reference docs", encoding="utf-8")
    (root / "code_helper.md").write_text("Old solved notes", encoding="utf-8")
    (root / "challenge_003_response.json").write_text("{}", encoding="utf-8")
    (root / ".gitignore").write_text(".env\n", encoding="utf-8")
    (root / ".env").write_text("TEST_ONLY_IGNORED_VALUE=not-a-secret", encoding="utf-8")
    git(root, "add", "--all")
    git(root, "commit", "-m", "Reference fixture")
    return root


def test_publish_isolated_release_and_refresh_preserve_main(repository: Path) -> None:
    source = git(repository, "rev-parse", "main")
    first = publish(repository, "main", "learner", False)
    assert git(repository, "rev-parse", "HEAD") == source
    assert git(repository, "status", "--porcelain") == ""
    assert git(repository, "branch", "--show-current") == "main"
    tree = git(repository, "ls-tree", "-r", "--name-only", "learner").splitlines()
    assert MARKER in tree
    assert ".env" not in tree
    assert "challenge_003_response.json" not in tree
    assert "tests/conftest.py" in tree
    assert "START_FROM_HERE.md" in tree
    assert "AGENTS.md" in tree
    assert "Old solved notes" not in git(repository, "show", "learner:code_helper.md")
    marker = json.loads(git(repository, "show", f"learner:{MARKER}"))
    assert marker["source_commit"] == source
    with pytest.raises(ValueError, match="use --refresh"):
        publish(repository, "main", "learner", False)
    (repository / "new-doc.md").write_text("Next release", encoding="utf-8")
    git(repository, "add", "new-doc.md")
    git(repository, "commit", "-m", "Update reference")
    second = publish(repository, "main", "learner", True)
    assert first != second
    assert first in git(repository, "show", "-s", "--format=%P", second)
    assert "new-doc.md" in git(repository, "ls-tree", "--name-only", "learner")
    assert git(repository, "worktree", "list", "--porcelain").count("worktree ") == 1


def test_release_refuses_personal_changes_and_reference_target(
    repository: Path,
) -> None:
    with pytest.raises(ValueError, match="must differ"):
        publish(repository, "main", "main", False)
    publish(repository, "main", "learner", False)
    git(repository, "switch", "learner")
    (repository / "my-work.md").write_text("Learner answer", encoding="utf-8")
    git(repository, "add", "my-work.md")
    git(repository, "commit", "-m", "My exercise answer")
    personal_commit = git(repository, "rev-parse", "HEAD")
    git(repository, "switch", "main")
    with pytest.raises(ValueError, match="personal commits"):
        publish(repository, "main", "learner", True)
    assert git(repository, "rev-parse", "learner") == personal_commit


def test_release_refuses_dirty_source(repository: Path) -> None:
    (repository / "README.md").write_text("Uncommitted work", encoding="utf-8")
    with pytest.raises(ValueError, match="Commit source changes"):
        publish(repository, "main", "learner", False)


def test_release_refuses_missing_startup_prompt(repository: Path) -> None:
    git(repository, "rm", "START_FROM_HERE.md")
    git(repository, "commit", "-m", "Remove required startup instructions")
    with pytest.raises(ValueError, match="Missing learner startup instructions"):
        publish(repository, "main", "learner", False)
    assert git(repository, "worktree", "list", "--porcelain").count("worktree ") == 1


def test_tracked_environment_is_rejected(repository: Path) -> None:
    # This test repository contains only the fake fixture value above.
    git(repository, "add", "--force", ".env")
    git(repository, "commit", "-m", "Accidentally track fixture environment")
    with pytest.raises(ValueError, match="Remove tracked environment"):
        publish(repository, "main", "learner", False)


def test_live_guard_requires_opt_in_without_calling_a_model(tmp_path: Path) -> None:
    (tmp_path / "conftest.py").write_text(LEARNER_TEST_GUARD, encoding="utf-8")
    (tmp_path / "test_challenge_001_sample.py").write_text(
        "def test_early_model_case():\n    assert True\n", encoding="utf-8"
    )
    (tmp_path / "test_mixed.py").write_text(
        "def test_live_agent_example():\n    assert True\n"
        "def test_local_example():\n    assert True\n",
        encoding="utf-8",
    )
    environment = {**os.environ, "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1"}
    for arguments, expected in (
        ([], "1 passed, 2 skipped"),
        (["--run-live"], "3 passed"),
    ):
        result = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", *arguments],
            cwd=tmp_path,
            env=environment,
            capture_output=True,
            text=True,
            check=False,
        )
        assert result.returncode == 0, result.stdout + result.stderr
        assert expected in result.stdout
