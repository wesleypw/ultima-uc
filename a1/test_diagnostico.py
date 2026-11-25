"""A01: testes da função itens_disponiveis. Escreva os casos que faltam."""
import unittest

from a1.diagnostico import itens_disponiveis

DADOS = [
    {"nome": "Notebook", "quantidade": 3},
    {"nome": "Projetor", "quantidade": 0},
    {"nome": "Cabo", "quantidade": 5},
]


class ItensDisponiveis(unittest.TestCase):
    def test_limite_um_devolve_os_que_tem_estoque(self):
        self.assertEqual(itens_disponiveis(DADOS, 1), ["Notebook", "Cabo"])

    def test_lista_vazia(self):
        self.assertEqual(itens_disponiveis([], 1), [])

    def test_quantidade_igual_ao_limite_e_incluida(self):
        equipamentos = [{"nome": "Mouse", "quantidade": 2}]
        self.assertEqual(itens_disponiveis(equipamentos, 2), ["Mouse"])

    def test_nao_altera_a_lista_recebida(self):
        equipamentos = [item.copy() for item in DADOS]
        original = [item.copy() for item in equipamentos]

        itens_disponiveis(equipamentos, 1)

        self.assertEqual(equipamentos, original)


if __name__ == "__main__":
    unittest.main()
