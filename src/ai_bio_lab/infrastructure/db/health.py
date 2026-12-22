"""SQLAlchemy implementation of the DatabaseHealthPort."""

from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker


class SqlAlchemyHealthAdapter:
    """Probes PostgreSQL connectivity via a lightweight SELECT 1 query."""

    def __init__(self, session_factory: sessionmaker[Session]) -> None:
        self._session_factory = session_factory

    def is_healthy(self) -> bool:
        """Return True if a PostgreSQL session executes SELECT 1 without error."""
        try:
            with self._session_factory() as session:
                session.execute(text("SELECT 1"))
            return True
        except SQLAlchemyError:
            return False
