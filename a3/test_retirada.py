"""A03: testes por partição e valor-limite."""

import unittest

from a3.pedidos import processar_pedidos
from a3.retirada import pode_retirar, saldo_apos_retirada


class PodeRetirar(unittest.TestCase):
    def test_pedido_dentro_da_faixa_e_aceito(self):
        self.assertTrue(pode_retirar(3, 2))
        self.assertEqual(saldo_apos_retirada(3, 2), 1)

    def test_pedido_zero_ou_negativo_e_recusado(self):
        for pedido in (0, -1):
            with self.subTest(pedido=pedido):
                self.assertFalse(pode_retirar(3, pedido))
                self.assertEqual(saldo_apos_retirada(3, pedido), 3)

    def test_pedido_acima_do_disponivel_e_recusado(self):
        self.assertFalse(pode_retirar(3, 4))
        self.assertEqual(saldo_apos_retirada(3, 4), 3)

    def test_limites_disponivel_e_disponivel_mais_um(self):
        self.assertTrue(pode_retirar(3, 1))
        self.assertTrue(pode_retirar(3, 3))
        self.assertFalse(pode_retirar(3, 4))

    def test_estoque_zerado(self):
        self.assertFalse(pode_retirar(0, 1))
        self.assertEqual(saldo_apos_retirada(0, 1), 0)


class Regressao(unittest.TestCase):
    def test_pedidos_encadeados(self):
        saldo, aceitos = processar_pedidos(3, [2, 5, -1])
        self.assertEqual(saldo, 1)
        self.assertEqual(aceitos, [2])


if __name__ == "__main__":
    unittest.main()
