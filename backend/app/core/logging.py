"""Logging bootstrap for backend services."""

import logging


def configure_logging(level: str = "INFO") -> None:
    """Configure process-wide logging once.

    Structured JSON logging and OpenTelemetry correlation are introduced in a later
    phase; this establishes a single canonical bootstrap point.
    """

    numeric_level = getattr(logging, level.upper(), logging.INFO)
    if not logging.getLogger().handlers:
        logging.basicConfig(
            level=numeric_level,
            format="%(asctime)s %(levelname)s %(name)s %(message)s",
        )
    else:
        logging.getLogger().setLevel(numeric_level)
