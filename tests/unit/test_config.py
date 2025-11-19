"""Tests for configuration module."""

from multi_agent_dialogue.config import Config


def test_default_config() -> None:
    """Test default configuration creation."""
    config = Config()

    assert config.server.host == "localhost"
    assert config.server.port == 8765
    assert config.session.default_turn_strategy == "round-robin"
    assert config.interrupt.enabled is True
    assert config.storage.storage_type == "sqlite"
