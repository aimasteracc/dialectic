"""Main server entry point."""

from pathlib import Path
from typing import Any

import click
import structlog

from multi_agent_dialogue.config import Config
from multi_agent_dialogue.logging_config import configure_logging

logger: Any = structlog.get_logger()


@click.command()  # type: ignore[misc]
@click.option(  # type: ignore[misc]
    "--config",
    "-c",
    type=click.Path(exists=True, path_type=Path),
    help="Path to configuration file",
)
@click.option("--host", "-h", default="localhost", help="Server host")  # type: ignore[misc]
@click.option("--port", "-p", default=8765, type=int, help="Server port")  # type: ignore[misc]
@click.option(  # type: ignore[misc]
    "--log-level",
    "-l",
    default="INFO",
    type=click.Choice(["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]),
    help="Log level",
)
def main(
    config: Path | None,
    host: str,
    port: int,
    log_level: str,
) -> None:
    """Start the Multi-Agent Dialogue MCP Server.

    Args:
        config: Path to configuration file
        host: Server host
        port: Server port
        log_level: Logging level
    """
    # Load configuration
    if config:
        cfg = Config.load_from_file(config)
    else:
        cfg = Config()
        cfg.server.host = host
        cfg.server.port = port

    # Configure logging
    configure_logging(log_level, cfg.logging.file)

    logger.info(
        "Starting Multi-Agent Dialogue Server",
        host=cfg.server.host,
        port=cfg.server.port,
        version="0.1.0",
    )

    # TODO: Initialize and start server components
    logger.info("Server initialization complete")


if __name__ == "__main__":
    main()
