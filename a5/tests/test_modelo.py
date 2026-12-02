"""Testes do modelo em objetos."""

import unittest

import a5.kit_legado as kit_legado
from a5.kits.modelo import ItemKit, Kit
from a5.kits.regras import QuantidadeInvalida


class ItemKitTests(unittest.TestCase):
    def test_criacao_e_retirada(self):
        item = ItemKit("Notebook", 2)
        self.assertEqual(item.retirar(1), 1)
        self.assertEqual(item.quantidade, 1)

    def test_retirar_tudo_deixa_zero(self):
        item = ItemKit("Cabo", 3)
        self.assertEqual(item.retirar(3), 0)

    def test_nome_e_quantidades_invalidos(self):
        with self.assertRaises(ValueError):
            ItemKit("", 2)
        for quantidade in (0, -1, True, "3"):
            with self.subTest(quantidade=quantidade):
                with self.assertRaises(QuantidadeInvalida):
                    ItemKit("Cabo", quantidade)

    def test_retirada_invalida_preserva_quantidade(self):
        for pedido in (0, -1, 4):
            with self.subTest(pedido=pedido):
                item = ItemKit("Cabo", 3)
                with self.assertRaises(QuantidadeInvalida):
                    item.retirar(pedido)
                self.assertEqual(item.quantidade, 3)

    def test_quantidade_e_somente_leitura(self):
        item = ItemKit("Cabo", 3)
        with self.assertRaises(AttributeError):
            item.quantidade = 10

    def test_representacao(self):
        self.assertEqual(repr(ItemKit("Cabo", 3)), "ItemKit('Cabo', 3)")


class KitTests(unittest.TestCase):
    def test_adicionar_devolve_o_mesmo_objeto(self):
        kit = Kit("Redes")
        item = kit.adicionar("Cabo", 3)
        self.assertIs(kit.itens[0], item)

    def test_kits_nao_compartilham_itens(self):
        redes = Kit("Redes")
        suporte = Kit("Suporte")
        redes.adicionar("Cabo", 3)
        self.assertEqual(redes.total(), 3)
        self.assertEqual(suporte.total(), 0)

    def test_itens_nao_permite_append_por_fora(self):
        kit = Kit("Redes")
        with self.assertRaises(AttributeError):
            kit.itens.append(ItemKit("Cabo", 3))


class Regressao(unittest.TestCase):
    def test_kit_legado_nao_compartilha_itens(self):
        redes = kit_legado.Kit("Redes")
        suporte = kit_legado.Kit("Suporte")
        redes.adicionar("Cabo", 3)
        self.assertEqual(suporte.total(), 0)


if __name__ == "__main__":
    unittest.main()
