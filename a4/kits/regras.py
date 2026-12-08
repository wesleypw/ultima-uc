"""Regras do domínio de kits."""


class QuantidadeInvalida(ValueError):
    """Entrada que não representa uma quantidade inteira positiva."""


def ler_quantidade(texto):
    """Recebe str e devolve um inteiro maior que zero."""
    if not isinstance(texto, str):
        raise TypeError("texto deve ser str")
    try:
        quantidade = int(texto)
    except (TypeError, ValueError) as erro:
        raise QuantidadeInvalida(
            f"Entrada recusada: '{texto}' não é um inteiro."
        ) from erro
    if quantidade <= 0:
        raise QuantidadeInvalida(
            f"Entrada recusada: '{texto}' deve ser maior que zero."
        )
    return quantidade
