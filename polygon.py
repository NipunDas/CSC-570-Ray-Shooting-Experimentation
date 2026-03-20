from dataclasses import dataclass
from point import Point

@dataclass
class Polygon:
    # vertex list in CCW order: each tuple[float, float] represents a point with x-y coordinates
    vertices: list[Point]
    # edge list in CCW order: each edge is defined by its two endpoints
    edges: list[tuple[Point, Point]]
