"""Health-check port for verifying infrastructure readiness."""

from typing import Protocol


class DatabaseHealthPort(Protocol):
    """Port used by the API layer to probe database connectivity."""

    def is_healthy(self) -> bool:
        """Return True if the backing database responds to a lightweight probe."""
        ...
