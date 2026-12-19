"""Application entry point for the modular backend package.

The production routes are being migrated incrementally from the root-level
compatibility application. Until that migration completes, this module exposes
the existing FastAPI application so deployment tooling can target a stable path.
"""

from api import app

__all__ = ["app"]
