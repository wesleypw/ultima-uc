# Aula 6 - Banco relacional dos kits

## Requisitos

- Python 3.12 ou mais novo.
- O shell SQLite integrado ao Python: `python -m sqlite3`.

## Ordem de execucao

Execute os comandos a partir da pasta `a6`.
Para recriar o banco do zero, remova `kits.db` antes.

```powershell
Get-Content sql/esquema.sql -Raw | python -m sqlite3 kits.db
Get-Content sql/dados.sql -Raw | python -m sqlite3 kits.db
Get-Content sql/operacoes.sql -Raw | python -m sqlite3 kits.db
Get-Content sql/integridade.sql -Raw | python -m sqlite3 kits.db
Get-Content sql/bonus.sql -Raw | python -m sqlite3 kits.db
```

## Resultados esperados

1. `esquema.sql` cria `kit` e `item` e ativa a integridade de chave estrangeira.
2. `dados.sql` cria dois kits e tres itens; os dois Cabos possuem ids diferentes.
3. `operacoes.sql` altera somente o item `id = 2`, remove somente o item `id = 3`
   e mantem o Cabo do primeiro kit intacto.
4. `integridade.sql` tenta inserir `kit_id = 99` e deve mostrar
   `FOREIGN KEY constraint failed`; a contagem antes e depois continua zero.
5. `bonus.sql` cadastra um kit vazio e o mostra com item e quantidade vazios.

## Evidencias

- Linha alterada: item com id 2.
- Linha removida: item com id 3.
- Linha intacta: Cabo com id 1.
- Teste de integridade: `FOREIGN KEY constraint failed`.
