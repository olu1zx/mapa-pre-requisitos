# Mapa de Pré-Requisitos

Aplicação web para organizar disciplinas e consultar suas dependências. O projeto usa um **grafo direcionado representado por lista de adjacência**, com implementação própria de Busca em Largura (BFS) e Busca em Profundidade (DFS).

## Tecnologias

- Python 3.10 ou superior
- Flask para servir a interface e a API
- HTML, CSS e JavaScript sem framework no navegador
- Persistência local em JSON

## Executar

No terminal, dentro desta pasta:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python run.py
```

Abra <http://127.0.0.1:5000>. Em um terminal que não usa PowerShell, ative o ambiente virtual conforme o sistema operacional; os demais comandos são os mesmos.

O mapa inicial fica em `data/grafo.json`. As alterações feitas pela interface são gravadas nesse arquivo. Para restaurar a demonstração original, substitua o JSON pelas versões do repositório.

## Como interpretar as arestas

Uma conexão `A → B` significa que **B é pré-requisito de A**. Por exemplo, `Estruturas de Dados → Programação I` indica que Programação I deve ser cursada antes de Estruturas de Dados.

## Estrutura do projeto

```text
app/                 Interface, endpoints e algoritmos
  graph.py           Lista de adjacência, BFS e DFS
  repository.py      Leitura e gravação do JSON
  routes.py          Rotas da interface e da API
  static/            CSS e JavaScript do navegador
  templates/         Página principal
data/grafo.json      Grafo inicial e persistido
docs/                Requisitos e manual do usuário
run.py               Inicialização do servidor local
```

## Documentação

- [Requisitos funcionais e não funcionais](docs/requisitos.md)
- [Manual do usuário](docs/manual.md)
- [Identificação do integrante](docs/equipe.md)
