"""Testes do modulo de conexao."""

import sqlite3
import tempfile
import unittest
from pathlib import Path

from kits.banco import abrir, caminho_banco, conexao_banco


RAIZ = Path(__file__).resolve().parent.parent


class TestBanco(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(pasta.cleanup)
        self.caminho = Path(pasta.name, "kits.db")
        con = sqlite3.connect(self.caminho)
        try:
            for script in ("esquema.sql", "dados.sql"):
                con.executescript((RAIZ / "sql" / script).read_text(encoding="utf-8"))
        finally:
            con.close()

    def contar_itens(self):
        con = sqlite3.connect(self.caminho)
        try:
            return con.execute("SELECT count(*) FROM item").fetchone()[0]
        finally:
            con.close()

    def test_caminho_padrao_fica_na_raiz_do_projeto(self):
        self.assertEqual(caminho_banco(), RAIZ / "kits.db")

    def test_abrir_liga_as_chaves_estrangeiras(self):
        con = abrir(self.caminho)
        self.addCleanup(con.close)
        self.assertEqual(con.execute("PRAGMA foreign_keys").fetchone(), (1,))

    def test_bloco_grava_quando_termina_bem(self):
        antes = self.contar_itens()
        with conexao_banco(self.caminho) as con:
            con.execute(
                "INSERT INTO item (kit_id, nome, quantidade) VALUES (1, 'Mouse', 2)"
            )
        self.assertEqual(self.contar_itens(), antes + 1)

    def test_banco_inexistente_nao_e_criado(self):
        caminho = Path(self.caminho).parent / "ausente.db"
        with self.assertRaises(FileNotFoundError):
            abrir(caminho)
        self.assertFalse(caminho.exists())

    def test_erro_desfaz_o_lote(self):
        antes = self.contar_itens()
        with self.assertRaises(sqlite3.IntegrityError):
            with conexao_banco(self.caminho) as con:
                con.execute(
                    "INSERT INTO item (kit_id, nome, quantidade) VALUES (1, 'Mouse', 2)"
                )
                con.execute(
                    "INSERT INTO item (kit_id, nome, quantidade) VALUES (99, 'Fantasma', 1)"
                )
        self.assertEqual(self.contar_itens(), antes)

    def test_conexao_fecha_mesmo_com_erro(self):
        captura = {}
        try:
            with conexao_banco(self.caminho) as con:
                captura["con"] = con
                raise RuntimeError("falha")
        except RuntimeError:
            pass
        with self.assertRaises(sqlite3.ProgrammingError):
            captura["con"].execute("SELECT 1")

