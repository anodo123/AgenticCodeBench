"""Local configuration without network calls or credential disclosure."""

import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
LEGACY_MODEL = "gpt-5.6-luna"

# Load only this checkout's file. Shell variables take precedence; never search
# a parent directory for another project's credentials or mutate a learner file.
load_dotenv(PROJECT_ROOT / ".env", override=False)


def api_key_configured() -> bool:
    """Report presence only; do not return credentials to diagnostics/logging."""
    return bool(os.getenv("OPENAI_API_KEY", "").strip())


def model_configured() -> bool:
    return bool(os.getenv("OPENAI_MODEL", "").strip())


def resolve_model(model: str | None = None) -> str:
    """Explicit solve override > OPENAI_MODEL > legacy reference default.

    Keeping the fallback preserves existing direct solve() callers. The learner
    CLI requires an explicit configured model before launching billable tests.
    """
    if model is not None:
        if not model.strip():
            raise ValueError("Model override must be a non-empty model ID")
        return model.strip()
    return os.getenv("OPENAI_MODEL", "").strip() or LEGACY_MODEL
