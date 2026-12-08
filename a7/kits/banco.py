"""Conexao com o banco SQLite dos kits."""

from contextlib import contextmanager
from pathlib import Path
import sqlite3


RAIZ_PROJETO = Path(__file__).resolve().parent.parent


def caminho_banco() -> Path:
    return RAIZ_PROJETO / "kits.db"


def abrir(caminho=None) -> sqlite3.Connection:
    destino = Path(caminho) if caminho is not None else caminho_banco()
    if not destino.exists():
        raise FileNotFoundError(
            f"Banco nao encontrado em '{destino}'. Execute os scripts da aula 6."
        )
    con = sqlite3.connect(destino)
    con.execute("PRAGMA foreign_keys = ON")
    return con


@contextmanager
def conexao_banco(caminho=None):
    con = abrir(caminho)
    try:
        yield con
        con.commit()
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()
