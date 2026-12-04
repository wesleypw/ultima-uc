# Modelo do banco dos kits

## Tabela kit

| coluna | tipo | regra |
|---|---|---|
| id | INTEGER | chave primaria |
| nome | TEXT | nao nulo |

## Tabela item

| coluna | tipo | regra |
|---|---|---|
| id | INTEGER | chave primaria |
| kit_id | INTEGER | chave estrangeira para kit(id), nao nulo |
| nome | TEXT | nao nulo |
| quantidade | INTEGER | nao nulo e maior que zero |

## Cardinalidade

Um kit tem zero ou varios itens; cada item pertence a exatamente um kit.
A lista `self._itens` da classe Kit foi substituida pela coluna `kit_id` da tabela
item. Essa coluna permite relacionar cada item a um kit e distingue os dois itens
chamados Cabo pelos seus ids.
