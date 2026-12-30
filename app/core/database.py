from mariadb import Connection, connect

from app.core.config import settings


def get_connection() -> Connection:
    return connect(
        host=settings.db_host,
        port=settings.db_port,
        user=settings.db_user,
        password=settings.db_password,
        database=settings.db_name,
    )

def create(query: str, params: tuple = ()) -> int:
    """Run an INSERT and return the new row's ID."""
    with get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(query, params)
        connection.commit()
        return cursor.lastrowid


def read(query: str, params: tuple = ()) -> list[dict]:
    """Run a SELECT and return the matching rows."""
    with get_connection() as connection:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(query, params)
        return cursor.fetchall()


def update(query: str, params: tuple = ()) -> int:
    """Run an UPDATE and return the number of changed rows."""
    return _modify(query, params)


def delete(query: str, params: tuple = ()) -> int:
    """Run a DELETE and return the number of deleted rows."""
    return _modify(query, params)


def _modify(query: str, params: tuple) -> int:
    with get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(query, params)
        connection.commit()
        return cursor.rowcount