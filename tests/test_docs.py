"""Smoke tests for documentation build."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.slow
def test_mkdocs_build_succeeds(tmp_path):
    """Verify ``mkdocs build --strict`` exits cleanly.

    Catches broken config, missing plugins, or incompatible
    dependency upgrades before they reach CI/deployment.
    """
    env = {**os.environ, "NO_MKDOCS_2_WARNING": "1"}
    result = subprocess.run(
        [sys.executable, "-m", "mkdocs", "build", "--strict",
         "--site-dir", str(tmp_path / "site")],
        capture_output=True,
        text=True,
        cwd=str(PROJECT_ROOT),
        env=env,
    )
    assert result.returncode == 0, (
        f"mkdocs build failed:\nstdout: {result.stdout}\nstderr: {result.stderr}"
    )
