def count_total_vertices(polygons: list[list[tuple[float, float]]]) -> int:
    return sum([len(p) for p in polygons])


def convert_polygon_vertices_to_edges(vertices: list[tuple[float, float]]) -> list[tuple[tuple[float, float], tuple[float, float]]]:
    """Converts a list of vertices of a polygon (in CCW order) to a list of edges defined by their endpoints"""
    edges = []
    for i in range(len(vertices)):
        v1 = vertices[i]
        v2 = vertices[(i + 1) % len(vertices)]
        edges.append((v1, v2))
    return edges
