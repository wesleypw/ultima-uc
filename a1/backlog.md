# Backlog inicial: aplicativo de kits

## História 1
Como pessoa responsável pelo estoque,
quero cadastrar itens com nome e quantidade,
para manter os materiais disponíveis para montar kits.

Critérios de aceite:
- Dado um nome e uma quantidade válidos, quando eu cadastrar o item, então ele deve ser salvo e ficar disponível para consulta.
- Dado um nome vazio ou uma quantidade inválida, quando eu tentar cadastrar, então o sistema deve recusar o cadastro e informar o problema.

## História 2
Como pessoa responsável pela montagem,
quero montar um kit com itens cadastrados e ver o total de itens,
para conferir a composição do kit.

Critérios de aceite:
- Dado um kit com itens e quantidades, quando eu consultar o kit, então devo ver seus itens e o total calculado.
- Dado um kit sem itens, quando eu consultar o total, então o sistema deve exibir zero sem falhar.

## História 3
Como pessoa responsável pelo estoque,
quero que quantidades menores ou iguais a zero sejam recusadas,
para evitar registros que não representam estoque válido.

Critérios de aceite:
- Dada uma quantidade maior que zero, quando eu salvar, então o sistema deve aceitá-la.
- Dada uma quantidade igual ou menor que zero, quando eu salvar, então o sistema deve recusá-la e explicar o motivo.

## Definição de pronto da dupla
1. Os critérios de aceite da história foram atendidos.
2. As entradas inválidas são recusadas com uma mensagem compreensível.
3. Os testes automatizados relacionados passam.
4. A alteração foi revisada pela dupla e a documentação afetada foi atualizada.

## Quadro
| A fazer | Fazendo | Revisão | Pronto |
|---|---|---|---|
| Cadastrar itens; montar kit e calcular total; validar quantidades | — | — | — |
