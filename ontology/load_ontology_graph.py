from rdflib import Graph, Namespace
from  pathlib import Path


def load_ontology_graph(data_dir: str) -> Graph:
    data_dir = Path(data_dir)
    g = Graph()

    schema = data_dir / "schema.ttl"
    if schema.exists():
        g.parse(schema.as_posix(), format="turtle")

    for ttl in sorted(data_dir.glob("*.ttl")):
        if ttl.name == "schema.ttl":
            continue
        g.parse(ttl.as_posix(), format="turtle")

    return g
