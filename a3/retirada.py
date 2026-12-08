"""A03: regras de retirada do estoque."""


def pode_retirar(disponivel, solicitada):
    return (
        isinstance(disponivel, int)
        and isinstance(solicitada, int)
        and not isinstance(disponivel, bool)
        and not isinstance(solicitada, bool)
        and disponivel >= 0
        and solicitada > 0
        and solicitada <= disponivel
    )


def saldo_apos_retirada(disponivel, solicitada):
    if pode_retirar(disponivel, solicitada):
        return disponivel - solicitada
    return disponivel


if __name__ == "__main__":
    casos = [(3, 2), (3, 4), (3, 3), (3, 0), (0, 1), (3, -1)]
    for disponivel, solicitada in casos:
        permitida = pode_retirar(disponivel, solicitada)
        saldo = saldo_apos_retirada(disponivel, solicitada)
        print(
            "Disponivel:", disponivel,
            "| Solicitada:", solicitada,
            "| Permitida:", permitida,
            "| Saldo:", saldo,
        )
