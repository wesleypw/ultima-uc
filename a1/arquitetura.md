# Camadas do aplicativo de kits

| Responsabilidade | Camada | Por quê |
|---|---|---|
| Mostrar mensagem de erro ao usuário | Apresentação (interface) | É a camada que conversa diretamente com a pessoa usuária. |
| Recusar quantidade menor ou igual a zero | Aplicação (regras de negócio) | A regra deve ser aplicada antes de persistir os dados. |
| Executar `INSERT` na tabela `item` | Persistência (acesso a dados) | Essa camada executa comandos e consultas no banco. |
| Ler o texto digitado no campo quantidade | Apresentação (interface) | A interface obtém os valores informados nos campos. |
| Calcular o total de itens de um kit | Aplicação (regras de negócio) | O cálculo representa uma regra do domínio do aplicativo. |
| Abrir e fechar a conexão com o banco | Persistência (acesso a dados) | Essa camada controla o ciclo de vida da conexão. |

## Decisão de arquitetura
**Contexto:** O aplicativo de kits precisa receber dados pela interface, validar quantidades,
calcular totais e armazenar itens em SQLite.

**Decisão:** Separar a apresentação, as regras da aplicação e o acesso a dados. A interface
coleta e exibe informações; a aplicação valida e calcula; a persistência conversa com o banco.

**Alternativa descartada:** Concentrar interface, validações e comandos SQL nos mesmos callbacks
da tela.

**Consequência:** As regras ficam mais fáceis de testar e as responsabilidades mais claras.
Como custo, a solução tem mais separação e estrutura do que um script pequeno em uma única camada.