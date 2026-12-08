"""Demonstracao de rollback em lote."""

import sqlite3

from kits.banco import conexao_banco


def contar_itens(caminho="kits.db"):
    with sqlite3.connect(caminho) as con:
        return con.execute("SELECT count(*) FROM item").fetchone()[0]


def main():
    antes = contar_itens()
    print(f"Itens antes: {antes}")
    try:
        with conexao_banco() as con:
            con.execute(
                "INSERT INTO item (kit_id, nome, quantidade) VALUES (1, 'Mouse', 2)"
            )
            con.execute(
                "INSERT INTO item (kit_id, nome, quantidade) VALUES (99, 'Fantasma', 1)"
            )
    except sqlite3.IntegrityError as erro:
        print(f"Recusado: {erro}")
    print(f"Itens depois: {contar_itens()}")


if __name__ == "__main__":
    main()
