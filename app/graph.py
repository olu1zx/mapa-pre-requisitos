"""Grafo direcionado de disciplinas e seus pré-requisitos.

Uma aresta A -> B significa que A exige B antes de poder ser cursada.
O armazenamento usa uma lista de adjacência própria: cada disciplina aponta
para uma lista de pré-requisitos diretos.
"""


class GraphError(ValueError):
    """Erro esperado de validação de uma operação sobre o grafo."""


class CourseGraph:
    def __init__(self) -> None:
        self._adjacency: dict[str, list[str]] = {}

    @property
    def vertices(self) -> list[str]:
        return list(self._adjacency)

    def add_vertex(self, name: str) -> None:
        clean_name = self._clean_name(name)
        if any(existing.casefold() == clean_name.casefold() for existing in self._adjacency):
            raise GraphError(f'A disciplina "{clean_name}" já está cadastrada.')
        self._adjacency[clean_name] = []

    def remove_vertex(self, name: str) -> None:
        clean_name = self._require_vertex(name)
        del self._adjacency[clean_name]
        for prerequisites in self._adjacency.values():
            if clean_name in prerequisites:
                prerequisites.remove(clean_name)

    def add_edge(self, course: str, prerequisite: str) -> None:
        course_name = self._require_vertex(course)
        prerequisite_name = self._require_vertex(prerequisite)
        if course_name == prerequisite_name:
            raise GraphError("Uma disciplina não pode ser pré-requisito de si mesma.")
        if prerequisite_name in self._adjacency[course_name]:
            raise GraphError("Essa dependência já está cadastrada.")
        self._adjacency[course_name].append(prerequisite_name)

    def remove_edge(self, course: str, prerequisite: str) -> None:
        course_name = self._require_vertex(course)
        prerequisite_name = self._require_vertex(prerequisite)
        if prerequisite_name not in self._adjacency[course_name]:
            raise GraphError("Essa dependência não existe.")
        self._adjacency[course_name].remove(prerequisite_name)

    def bfs(self, start: str) -> list[list[str]]:
        """Retorna os pré-requisitos alcançáveis agrupados por número de saltos."""
        start_name = self._require_vertex(start)
        visited = {start_name}
        queue = [start_name]
        first_unread = 0
        levels: list[list[str]] = [[start_name]]
        depth = {start_name: 0}

        while first_unread < len(queue):
            current = queue[first_unread]
            first_unread += 1
            next_depth = depth[current] + 1
            for neighbor in self._adjacency[current]:
                if neighbor in visited:
                    continue
                visited.add(neighbor)
                depth[neighbor] = next_depth
                queue.append(neighbor)
                while len(levels) <= next_depth:
                    levels.append([])
                levels[next_depth].append(neighbor)

        return levels

    def analyze(self) -> dict[str, object]:
        """Detecta ciclos com DFS iterativa e, se acíclico, sugere uma ordem.

        Como as arestas apontam da disciplina para o pré-requisito, a ordem
        de finalização da DFS já coloca cada pré-requisito antes da disciplina.
        """
        state: dict[str, int] = {}  # 0 = não visitado, 1 = ativo, 2 = concluído
        finished: list[str] = []

        for start in self._adjacency:
            if state.get(start, 0) != 0:
                continue

            path = [start]
            path_position = {start: 0}
            state[start] = 1
            stack: list[tuple[str, int]] = [(start, 0)]

            while stack:
                current, next_index = stack[-1]
                neighbors = self._adjacency[current]

                if next_index == len(neighbors):
                    stack.pop()
                    state[current] = 2
                    path_position.pop(current, None)
                    path.pop()
                    finished.append(current)
                    continue

                neighbor = neighbors[next_index]
                stack[-1] = (current, next_index + 1)
                neighbor_state = state.get(neighbor, 0)

                if neighbor_state == 0:
                    state[neighbor] = 1
                    path_position[neighbor] = len(path)
                    path.append(neighbor)
                    stack.append((neighbor, 0))
                elif neighbor_state == 1:
                    cycle_start = path_position[neighbor]
                    return {
                        "tem_ciclo": True,
                        "ciclo": path[cycle_start:] + [neighbor],
                        "ordem_sugerida": [],
                    }

        return {
            "tem_ciclo": False,
            "ciclo": [],
            "ordem_sugerida": finished,
        }

    def to_dict(self) -> dict[str, object]:
        return {
            "vertices": self.vertices,
            "arestas": [
                {"disciplina": course, "pre_requisito": prerequisite}
                for course, prerequisites in self._adjacency.items()
                for prerequisite in prerequisites
            ],
            "lista_adjacencia": {
                course: list(prerequisites)
                for course, prerequisites in self._adjacency.items()
            },
        }

    @classmethod
    def from_dict(cls, data: object) -> "CourseGraph":
        if not isinstance(data, dict):
            raise GraphError("O arquivo de dados precisa conter um objeto JSON.")
        vertices = data.get("vertices")
        edges = data.get("arestas")
        if not isinstance(vertices, list) or not isinstance(edges, list):
            raise GraphError("O JSON precisa conter listas de vértices e arestas.")

        graph = cls()
        for vertex in vertices:
            if not isinstance(vertex, str):
                raise GraphError("Cada disciplina precisa ser um texto.")
            graph.add_vertex(vertex)

        for edge in edges:
            if not isinstance(edge, dict):
                raise GraphError("Cada aresta precisa informar disciplina e pré-requisito.")
            graph.add_edge(edge.get("disciplina", ""), edge.get("pre_requisito", ""))
        return graph

    def _require_vertex(self, name: str) -> str:
        clean_name = self._clean_name(name)
        if clean_name not in self._adjacency:
            raise GraphError(f'A disciplina "{clean_name}" não foi encontrada.')
        return clean_name

    @staticmethod
    def _clean_name(name: str) -> str:
        if not isinstance(name, str):
            raise GraphError("O nome da disciplina precisa ser um texto.")
        clean_name = name.strip()
        if not clean_name:
            raise GraphError("Informe o nome da disciplina.")
        if len(clean_name) > 80:
            raise GraphError("O nome pode ter no máximo 80 caracteres.")
        return clean_name
