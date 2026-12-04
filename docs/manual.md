# Manual do usuário — Mapa de Pré-Requisitos

## 1. Instalação e execução

1. Instale Python 3.10 ou superior.
2. Abra um terminal na pasta do projeto.
3. Crie e ative o ambiente virtual e instale as dependências:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

4. Inicie o servidor:

   ```powershell
   python run.py
   ```

5. No navegador, acesse <http://127.0.0.1:5000>.
6. Para encerrar, volte ao terminal e pressione `Ctrl+C`.

Em macOS ou Linux, use `source .venv/bin/activate` para ativar o ambiente virtual.

## 2. Entender a tela

- **Disciplinas** conta os vértices cadastrados.
- **Dependências** conta as arestas do grafo.
- **Integridade do mapa** informa se há um ciclo.
- **Editar o mapa** permite inserir disciplinas e dependências.
- **Encontrar uma rota** executa BFS por níveis e oferece a análise DFS.
- **Topologia do curso** mostra cada disciplina e seus pré-requisitos diretos.

Uma seta `A → B` significa: **B precisa vir antes de A**. Assim, `Estruturas de Dados → Programação I` quer dizer que Programação I é pré-requisito.

## 3. Cadastrar disciplinas

1. No campo **Nova disciplina**, digite o nome, por exemplo `Cálculo I`.
2. Clique em **Adicionar**.
3. A nova disciplina aparecerá na topologia e nas opções de busca.

O sistema não aceita nomes vazios, repetidos (ignorando maiúsculas/minúsculas) ou com mais de 80 caracteres.

## 4. Criar e remover dependências

1. Em **Criar dependência**, escolha a disciplina que exige um conteúdo.
2. Escolha o pré-requisito que deve ser cursado antes.
3. Clique em **Conectar disciplinas**.
4. A conexão aparece no cartão da disciplina.

Exemplo: escolha `Estruturas de Dados` como disciplina e `Programação I` como pré-requisito. O grafo passa a conter a aresta `Estruturas de Dados → Programação I`.

Para remover só a conexão, clique no `×` ao lado do pré-requisito. Para apagar uma disciplina e todas as conexões ligadas a ela, clique no `×` no canto do cartão da disciplina. As ações mostram mensagens de confirmação ou de erro.

## 5. Consultar pré-requisitos com BFS

1. Selecione uma disciplina em **Começar por uma disciplina**.
2. Clique em **Buscar níveis**.
3. Leia os resultados: `N0` é a disciplina inicial, `N1` contém seus pré-requisitos diretos, `N2` os pré-requisitos dos itens de N1, e assim por diante.

Por exemplo, ao iniciar em `Estruturas de Dados`, o nível 0 contém Estruturas de Dados, o nível 1 contém Programação I e o nível 2 contém Algoritmos e Lógica.

## 6. Detectar ciclos e obter uma ordem

Clique na seta da seção **Validar a sequência**. A DFS verifica o grafo inteiro:

- Sem ciclos, o sistema mostra uma ordem sugerida em que os pré-requisitos vêm antes das disciplinas dependentes.
- Com ciclo, o sistema mostra a sequência circular. Remova uma das dependências indicadas para corrigir o currículo.

Um exemplo de ciclo é `A → B → C → A`. Ele significa que cada disciplina acaba dependendo de si mesma por uma cadeia de pré-requisitos.

## 7. Persistência dos dados

As alterações são salvas em `data/grafo.json` e permanecem após reiniciar a aplicação. Para voltar ao exemplo original, restaure esse arquivo usando a versão inicial do repositório.
