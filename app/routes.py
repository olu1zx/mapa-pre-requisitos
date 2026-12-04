from flask import Blueprint, current_app, jsonify, render_template, request

from .graph import GraphError


api = Blueprint("api", __name__)


def _store():
    return current_app.config["GRAPH_STORE"]


def _payload() -> dict:
    value = request.get_json(silent=True)
    if not isinstance(value, dict):
        raise GraphError("Envie os dados da operação em formato JSON.")
    return value


def _error(message: str, status: int = 400):
    return jsonify({"erro": message}), status


@api.errorhandler(GraphError)
def handle_graph_error(error: GraphError):
    return _error(str(error))


@api.get("/")
def home():
    return render_template("index.html")


@api.get("/api/grafo")
def get_graph():
    return jsonify(_store().graph.to_dict())


@api.post("/api/vertices")
def add_vertex():
    payload = _payload()
    store = _store()
    store.graph.add_vertex(payload.get("nome", ""))
    store.save()
    return jsonify({"mensagem": "Disciplina cadastrada.", "grafo": store.graph.to_dict()}), 201


@api.delete("/api/vertices")
def delete_vertex():
    payload = _payload()
    store = _store()
    store.graph.remove_vertex(payload.get("nome", ""))
    store.save()
    return jsonify({"mensagem": "Disciplina e dependências relacionadas removidas.", "grafo": store.graph.to_dict()})


@api.post("/api/arestas")
def add_edge():
    payload = _payload()
    store = _store()
    store.graph.add_edge(
        payload.get("disciplina", ""),
        payload.get("pre_requisito", ""),
    )
    store.save()
    return jsonify({"mensagem": "Pré-requisito cadastrado.", "grafo": store.graph.to_dict()}), 201


@api.delete("/api/arestas")
def delete_edge():
    payload = _payload()
    store = _store()
    store.graph.remove_edge(
        payload.get("disciplina", ""),
        payload.get("pre_requisito", ""),
    )
    store.save()
    return jsonify({"mensagem": "Pré-requisito removido.", "grafo": store.graph.to_dict()})


@api.get("/api/bfs")
def run_bfs():
    start = request.args.get("inicio", "")
    levels = _store().graph.bfs(start)
    return jsonify({"inicio": start, "niveis": levels})


@api.get("/api/analise")
def analyze_graph():
    return jsonify(_store().graph.analyze())
