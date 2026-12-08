# Aula 7 - Conexao com o banco

## Requisitos

- Python 3.12 ou mais novo.
- Scripts da aula 6 disponiveis em `sql/esquema.sql` e `sql/dados.sql`.

## Entregaveis

- `kits/banco.py`: `abrir`, `caminho_banco` e `conexao_banco`.
- `tests/test_banco.py`: testes de caminho, FK, commit, rollback e fechamento.
- `cadastrar_lote.py`: demonstracao de rollback em lote.

## Execucao

```powershell
python -m unittest discover -s tests -p "test_*.py"
python cadastrar_lote.py
```
