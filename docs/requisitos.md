# Requisitos do projeto — Mapa de Pré-Requisitos

## Contexto

O sistema representa um currículo acadêmico por um grafo direcionado. Cada vértice representa uma disciplina e uma aresta `A → B` indica que B precisa ser cursada antes de A. O mapa ajuda estudantes a consultar dependências e a identificar ciclos que inviabilizam uma sequência curricular.

## Requisitos funcionais (RF)

| ID | Requisito |
| --- | --- |
| RF01 | O sistema deve exibir as disciplinas cadastradas e seus pré-requisitos diretos como lista de adjacência. |
| RF02 | O usuário deve poder inserir uma disciplina com nome não vazio e de até 80 caracteres. |
| RF03 | O usuário deve poder remover uma disciplina; as arestas ligadas a ela também devem ser removidas. |
| RF04 | O usuário deve poder criar uma dependência direcionada entre duas disciplinas já cadastradas. |
| RF05 | O usuário deve poder remover uma dependência existente sem remover as disciplinas. |
| RF06 | O sistema deve rejeitar nomes duplicados, vértices inexistentes, arestas duplicadas, auto dependência e campos vazios, mostrando uma mensagem compreensível. |
| RF07 | O sistema deve executar BFS a partir de uma disciplina e exibir os pré-requisitos alcançáveis agrupados por número de arestas percorridas. |
| RF08 | O sistema deve executar DFS em todos os componentes do grafo, detectar ciclos e apresentar um ciclo encontrado quando houver. |
| RF09 | Se o grafo não tiver ciclos, o sistema deve exibir uma ordem sugerida com pré-requisitos antes das disciplinas dependentes. |
| RF10 | O sistema deve atualizar os totais de vértices e arestas e indicar se o mapa possui ciclos. |
| RF11 | O sistema deve persistir alterações no arquivo JSON local e carregá-las ao iniciar. |

## Requisitos não funcionais (RNF)

| ID | Requisito |
| --- | --- |
| RNF01 | O backend deve ser escrito em Python 3.10 ou superior; a interface usa HTML, CSS e JavaScript. |
| RNF02 | O grafo deve usar lista de adjacência própria: um dicionário associa cada disciplina a uma lista de pré-requisitos. A lista é a representação do grafo; BFS e DFS são percursos implementados no projeto. |
| RNF03 | A inserção e a remoção de vértices percorrem os vértices/arestas para manter a lista de adjacência; a inclusão/remoção de uma aresta busca as disciplinas e vizinhos em suas listas. |
| RNF04 | A BFS deve percorrer os vértices alcançáveis e suas arestas em `O(V + E)` no componente explorado, usando uma lista como fila e um índice do próximo elemento. |
| RNF05 | A DFS deve percorrer todos os componentes em `O(V + E)`, usando estados de visita e pilha próprios para detectar arestas de retorno e ciclos. |
| RNF06 | A ordem sugerida deve ser calculada em `O(V + E)` e só pode ser apresentada quando o grafo for acíclico. |
| RNF07 | Os dados devem ser gravados em JSON UTF-8 no diretório local do projeto, sem serviço externo de banco de dados. |
| RNF08 | A interface deve funcionar em navegadores modernos em telas de computador e celular, com textos em português, rótulos e mensagens de estado. |
| RNF09 | Operações inválidas devem retornar mensagens controladas, sem encerrar o servidor por entradas vazias ou disciplinas/arestas inexistentes. |
| RNF10 | A aplicação deve ser executável localmente em Windows, macOS e Linux com Python e dependências listadas em `requirements.txt`. |

## Premissas e limites

- O grafo é direcionado e não ponderado.
- A BFS segue as arestas da disciplina para seus pré-requisitos; portanto, seus níveis mostram dependências cada vez mais distantes.
- A DFS e a validação de ciclos consideram todos os vértices, inclusive componentes desconectados.
- O arquivo JSON fica no disco local; não há autenticação nem edição simultânea entre vários computadores.
