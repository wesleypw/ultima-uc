"""Testes das regras e da apresentação da Aula 4."""

import unittest

from a4.app import descrever
from a4.kits.regras import QuantidadeInvalida, ler_quantidade


class LerQuantidade(unittest.TestCase):
    def test_inteiro_positivo_e_aceito(self):
        self.assertEqual(ler_quantidade("2"), 2)

    def test_espacos_e_sinal_positivo(self):
        self.assertEqual(ler_quantidade(" +3 "), 3)

    def test_zero_e_negativos(self):
        for texto in ("0", "-1"):
            with self.subTest(texto=texto):
                with self.assertRaises(QuantidadeInvalida):
                    ler_quantidade(texto)

    def test_texto_nao_inteiro_preserva_causa(self):
        for texto in ("abc", "3.5"):
            with self.subTest(texto=texto):
                with self.assertRaises(QuantidadeInvalida) as contexto:
                    ler_quantidade(texto)
                self.assertIsInstance(contexto.exception.__cause__, ValueError)

    def test_quantidade_invalida_e_value_error(self):
        self.assertTrue(issubclass(QuantidadeInvalida, ValueError))

    def test_none_fora_do_contrato(self):
        with self.assertRaises(TypeError):
            ler_quantidade(None)


class App(unittest.TestCase):
    def test_descrever_valor_valido(self):
        self.assertEqual(descrever("2"), "Quantidade pronta: 2")

    def test_descrever_valor_invalido(self):
        resultado = descrever("abc")
        self.assertTrue(resultado.startswith("Entrada recusada:"))


if __name__ == "__main__":
    unittest.main()
