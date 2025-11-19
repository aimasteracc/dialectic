"""Pytest configuration and fixtures."""

from typing import Any

import pytest


@pytest.fixture()  # type: ignore[misc]
def sample_config() -> dict[str, Any]:
    """Provide sample configuration for tests.

    Returns:
        dict[str, Any]: Sample configuration
    """
    return {
        "server": {"host": "localhost", "port": 8765},
        "logging": {"level": "DEBUG"},
    }
