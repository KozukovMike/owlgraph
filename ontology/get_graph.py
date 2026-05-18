from fastapi import Request
from rdflib import Graph, Namespace


def get_graph(request: Request) -> Graph:
    return request.app.state.graph

def get_ex(request: Request) -> Namespace:
    return request.app.state.EX


_graph: Graph | None = None
_EX: Namespace | None = None


def init_ontology_state(graph: Graph, ex: Namespace) -> None:
    global _graph, _EX
    _graph = graph
    _EX = ex


def get_graph_bot() -> Graph:
    if _graph is None:
        raise RuntimeError("Ontology graph is not initialized")
    return _graph


def get_ex_bot() -> Namespace:
    if _EX is None:
        raise RuntimeError("Ontology namespace is not initialized")
    return _EX
