from contextlib import asynccontextmanager
from rdflib import Namespace

from ontology.load_ontology_graph import load_ontology_graph
from  config import  ONTOLOGY_DIR, NAMESPACE

@asynccontextmanager
async def load_ontology_graph_lifespan(app):
    app.state.graph = load_ontology_graph(ONTOLOGY_DIR)
    app.state.EX = Namespace(NAMESPACE)
    yield
