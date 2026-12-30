"""Local setup, routing and spend-guard tests; never call a model."""

import json
import os
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

from agentic_code_bench import config, learn
from agentic_code_bench.core import model

ROOT = Path(__file__).resolve().parents[2]


def test_model_precedence_preserves_explicit_override(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("OPENAI_MODEL", "account-model")
    assert config.resolve_model() == "account-model"
    assert config.resolve_model("explicit-model") == "explicit-model"
    monkeypatch.delenv("OPENAI_MODEL")
    assert config.resolve_model() == config.LEGACY_MODEL
    with pytest.raises(ValueError, match="non-empty"):
        config.resolve_model(" ")


def test_request_uses_configured_model_and_preserves_chain(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Request construction only; the SDK transport is a local recording stub."""
    requests: list[dict[str, Any]] = []

    def create(**arguments: Any) -> object:
        requests.append(arguments)
        return SimpleNamespace(id="recorded-response")

    monkeypatch.setenv("OPENAI_MODEL", "account-model")
    monkeypatch.setattr(
        model,
        "get_openai_client",
        lambda: SimpleNamespace(responses=SimpleNamespace(create=create)),
    )
    model.call_openai_model([], [], previous_response_id="prior-response")
    assert requests[0]["model"] == "account-model"
    assert requests[0]["previous_response_id"] == "prior-response"
    model.call_openai_model([], [], model="explicit-model")
    assert requests[1]["model"] == "explicit-model"


def test_doctor_does_not_disclose_credentials(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    sentinel = "local-fixture-value-never-display"
    monkeypatch.setenv("OPENAI_API_KEY", sentinel)
    monkeypatch.setenv("OPENAI_MODEL", "account-model")
    assert learn.main(["doctor", "--live-config"], root=ROOT) == 0
    output = capsys.readouterr().out
    assert sentinel not in output
    assert "OPENAI_API_KEY: configured" in output
    assert "No network request" in output
    monkeypatch.delenv("OPENAI_API_KEY")
    assert learn.main(["doctor", "--live-config"], root=ROOT) == 1


def test_start_shows_one_question_without_answer_key(
    capsys: pytest.CaptureFixture[str],
) -> None:
    assert learn.main(["start", "1"], root=ROOT) == 0
    output = capsys.readouterr().out
    assert "Challenge 001" in output
    assert "Opening design question" in output
    assert "Coach review criteria" not in output
    assert "No model called" in output
    assert learn.main(["start", "999"], root=ROOT) == 1


def test_check_never_starts_live_work_implicitly(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def forbidden(*args: Any, **kwargs: Any) -> None:
        pytest.fail("No subprocess should start before explicit live opt-in/config")

    monkeypatch.setattr(learn.subprocess, "run", forbidden)
    assert learn.main(["check", "001"], root=ROOT) == 2
    assert learn.main(["check", "008", "--live"], root=ROOT) == 2
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    assert learn.main(["check", "001", "--live"], root=ROOT) == 1


def test_mixed_evaluator_routing_and_exit_code(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    lesson = learn.lesson_for(ROOT, "015")
    observed: list[list[str]] = []

    def record(arguments: list[str], **kwargs: Any) -> SimpleNamespace:
        observed.append(arguments)
        return SimpleNamespace(returncode=7)

    monkeypatch.setattr(learn.subprocess, "run", record)
    assert learn.check(tmp_path, lesson, live=False) == 7
    assert observed[-1][-2:] == ["-k", "not live_agent"]
    (tmp_path / ".learner-release.json").write_text("{}", encoding="utf-8")
    monkeypatch.setenv("OPENAI_API_KEY", "local-fixture-value")
    monkeypatch.setenv("OPENAI_MODEL", "account-model")
    # Exercise the routing, not setup inspection for this minimal directory.
    monkeypatch.setattr(learn, "doctor", lambda *args, **kwargs: 0)
    assert learn.check(tmp_path, lesson, live=True) == 7
    assert "live_agent" in observed[-1]
    assert "--run-live" in observed[-1] and "-s" in observed[-1]


def test_report_is_private_and_never_overwritten(tmp_path: Path) -> None:
    folder = tmp_path / "learning"
    folder.mkdir()
    (folder / "PROGRESS_TEMPLATE.md").write_text("Challenge NNN", encoding="utf-8")
    lesson = {"number": "001"}
    assert learn.create_report(tmp_path, lesson) == 0
    path = tmp_path / ".learning/progress/001.md"
    path.write_text("My own answer", encoding="utf-8")
    assert learn.create_report(tmp_path, lesson) == 1
    assert path.read_text(encoding="utf-8") == "My own answer"


def test_curriculum_can_be_listed_without_credentials(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    assert learn.main(["list"], root=ROOT) == 0
    assert len(capsys.readouterr().out.strip().splitlines()) == len(
        json.loads((ROOT / "learning/curriculum.json").read_text())["lessons"]
    )


def test_console_pytest_discovers_tooling_without_pythonpath() -> None:
    """A fresh install uses pytest's console entry point, not python -m pytest."""
    executable = Path(sys.executable).with_name(
        "pytest.exe" if os.name == "nt" else "pytest"
    )
    environment = dict(os.environ)
    environment.pop("PYTHONPATH", None)
    result = subprocess.run(
        [str(executable), "--collect-only", "tests/learning", "-q"],
        cwd=ROOT,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "tests collected" in result.stdout
