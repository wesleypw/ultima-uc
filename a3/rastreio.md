# Rastreio da retirada

| Caso | Disponível | Solicitada | Permitida | Saldo |
|---|---:|---:|---|---:|
| C01 | 3 | 2 | True | 1 |
| C02 | 3 | 4 | False | 3 |
| C03 | 3 | 3 | True | 0 |
| C04 | 3 | 0 | False | 3 |
| C05 | 0 | 1 | False | 0 |
| C06 | 3 | -1 | False | 3 |

Pedidos encadeados iniciando em 3: pedir 2 aceita e deixa 1; pedir 5 recusa e mantém 1; pedir -1 recusa e mantém 1.
