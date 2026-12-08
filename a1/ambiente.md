# Minha estação (A01)

| Verificação | Terminal | IDE |
|---|---|---|
| `python --version` | Python 3.12.6 | Python 3.12.6 |
| `sys.executable` | `C:\Python312\python.exe` | `C:\Python312\python.exe` |
| `python -m sqlite3 -v` | SQLite 3.45.3 | Não se aplica |
| Tkinter disponível | Sim (`import tkinter`) | Sim (interface aberta) |

**Mesmo Python nos dois meios?** Sim. A versão e o executável são iguais.

**Pendência/erro encontrado:** a instrução `feche a janela que abrir` foi digitada como parte
do comando no PowerShell, que tentou executá-la como outro comando e gerou um erro.

Para testar a interface, execute apenas `python -m tkinter` e feche a janela que abrir.
 