"""Configuration management for the multi-agent dialogue system."""

import json
from pathlib import Path
from typing import Any

import structlog
from pydantic import BaseModel, Field

logger: Any = structlog.get_logger()


class ServerConfig(BaseModel):
    """Server configuration."""

    host: str = Field(default="localhost", description="Server host")
    port: int = Field(default=8765, description="Server port")
    protocol: str = Field(default="ws", description="Protocol (ws or wss)")


class SessionDefaultConfig(BaseModel):
    """Default session configuration."""

    default_turn_strategy: str = Field(default="round-robin", description="Default turn strategy")
    default_interrupt_threshold: float = Field(
        default=0.7,
        description="Default interrupt threshold",
    )
    default_max_turn_duration: int = Field(
        default=300000,
        description="Default max turn duration in milliseconds",
    )
    default_context_window_size: int = Field(default=50, description="Default context window size")


class InterruptFactorWeights(BaseModel):
    """Interrupt factor weights."""

    error_correction: float = Field(default=0.4, description="Error correction weight")
    critical_info: float = Field(default=0.3, description="Critical info weight")
    logical_contradiction: float = Field(default=0.2, description="Logical contradiction weight")
    clarification: float = Field(default=0.1, description="Clarification weight")


class InterruptConfig(BaseModel):
    """Interrupt configuration."""

    enabled: bool = Field(default=True, description="Enable interrupt mechanism")
    factors: InterruptFactorWeights = Field(
        default_factory=InterruptFactorWeights,
        description="Interrupt factor weights",
    )


class StorageConfig(BaseModel):
    """Storage configuration."""

    storage_type: str = Field(default="sqlite", description="Storage type")
    path: str = Field(default="./data/dialogue.db", description="Database path")
    export_format: str = Field(default="markdown", description="Export format")


class LoggingConfig(BaseModel):
    """Logging configuration."""

    level: str = Field(default="info", description="Log level")
    file: str = Field(default="./logs/server.log", description="Log file path")


class Config(BaseModel):
    """Main configuration."""

    server: ServerConfig = Field(default_factory=ServerConfig, description="Server config")
    session: SessionDefaultConfig = Field(
        default_factory=SessionDefaultConfig,
        description="Session defaults",
    )
    interrupt: InterruptConfig = Field(
        default_factory=InterruptConfig,
        description="Interrupt config",
    )
    storage: StorageConfig = Field(default_factory=StorageConfig, description="Storage config")
    logging: LoggingConfig = Field(default_factory=LoggingConfig, description="Logging config")

    @classmethod
    def load_from_file(cls, path: Path) -> "Config":
        """Load configuration from file.

        Args:
            path: Path to configuration file

        Returns:
            Config: Loaded configuration
        """
        with path.open() as f:
            data: dict[str, Any] = json.load(f)
        return cls(**data)

    def save_to_file(self, path: Path) -> None:
        """Save configuration to file.

        Args:
            path: Path to save configuration
        """
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w") as f:
            json.dump(self.model_dump(), f, indent=2)
