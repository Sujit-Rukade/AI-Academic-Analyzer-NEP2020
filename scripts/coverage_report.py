"""Run the Python test coverage report with NumPy preloaded."""

from importlib import import_module

import pytest


def main() -> int:
    import_module("numpy")
    return pytest.main(["--cov", "--cov-report=term-missing"])


if __name__ == "__main__":
    raise SystemExit(main())
