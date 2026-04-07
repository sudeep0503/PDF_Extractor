from core.graph.adjacency import build_adjacency


def build_graph(cells):
    graph = {
        "nodes": {},
        "edges": {}
    }

    for cell in cells:
        graph["nodes"][cell["id"]] = cell

    adjacency = build_adjacency(cells)

    for node_id, neighbors in adjacency.items():
        graph["edges"][node_id] = neighbors

    return graph