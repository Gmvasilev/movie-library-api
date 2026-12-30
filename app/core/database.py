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