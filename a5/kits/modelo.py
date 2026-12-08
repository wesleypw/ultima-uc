"""Modelo do domínio de kits em objetos."""

from a5.kits.regras import QuantidadeInvalida


class ItemKit:
    def __init__(self, nome, quantidade):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome do item não pode ser vazio.")
        if (
            not isinstance(quantidade, int)
            or isinstance(quantidade, bool)
            or quantidade <= 0
        ):
            raise QuantidadeInvalida(
                "A quantidade deve ser um inteiro positivo."
            )
        self.nome = nome.strip()
        self._quantidade = quantidade

    @property
    def quantidade(self):
        return self._quantidade

    def retirar(self, quantidade):
        if (
            not isinstance(quantidade, int)
            or isinstance(quantidade, bool)
            or quantidade <= 0
        ):
            raise QuantidadeInvalida(
                "A retirada deve ser um inteiro positivo."
            )
        if quantidade > self._quantidade:
            raise QuantidadeInvalida(
                "A retirada não pode exceder a quantidade disponível."
            )
        self._quantidade -= quantidade
        return self._quantidade

    def __repr__(self):
        return f"ItemKit({self.nome!r}, {self._quantidade})"


class Kit:
    def __init__(self, nome):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome do kit não pode ser vazio.")
        self.nome = nome.strip()
        self._itens = []

    @property
    def itens(self):
        return tuple(self._itens)

    def adicionar(self, nome, quantidade):
        item = ItemKit(nome, quantidade)
        self._itens.append(item)
        return item

    def total(self):
        return sum(item.quantidade for item in self._itens)
