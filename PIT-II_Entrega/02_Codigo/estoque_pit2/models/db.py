"""Acesso ao banco de dados (camada Model)."""
from contextlib import contextmanager

import pymysql
from pymysql.cursors import DictCursor

from config import DB_CONFIG


def get_connection():
    return pymysql.connect(cursorclass=DictCursor, autocommit=False, **DB_CONFIG)


@contextmanager
def cursor():
    """Entrega um cursor; faz commit no sucesso e rollback em caso de erro."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            yield cur
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
