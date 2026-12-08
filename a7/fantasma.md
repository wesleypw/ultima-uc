@contextmanager
def conexao_banco(caminho=None):
    con = abrir(caminho or caminho_banco())
    try:
        yield con
    finally:
        con.commit()
        con.close()