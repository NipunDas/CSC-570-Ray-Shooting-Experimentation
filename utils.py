import math
from point import Point
from ray import Ray

def orient(a: Point, b: Point, c: Point) -> float:
    """Performs an orientation test to determine if 3 points make a left (+) or right (-) hand turn"""
    # formula based on determinant of 3x3 matrix (outlined in lecture notes)
    return (b.x * c.y - b.y * c.x) - (a.x * (c.y - b.y)) + (a.y * (c.x - b.x))


def ray_intersects_edge(ray: Ray, edge: tuple[float, float], epsilon: float = 1e-9) -> tuple[Point, float] | None:
    """
    Return the intersection between a ray and an edge, or None if they do not intersect.

    Args:
        ray: A ray with an origin point and a direction angle in radians.
        edge: A pair of points representing the edge endpoints.
        epsilon: Small tolerance for floating-point comparisons.

    Returns:
        A tuple of:
            (intersection_point, ray_length)

        where:
        - intersection_point is the Point where the ray hits the edge
        - ray_length is the distance from the ray origin to that point

        Returns None if there is no intersection.

    Notes:
        - The ray extends infinitely from ray.origin in ray.direction.
        - The edge includes both of its endpoints.
        - Collinear/overlapping cases are treated as no intersection here.
    """

    def cross(a: Point, b: Point) -> float:
        return a.x * b.y - a.y * b.x

    def subtract(a: Point, b: Point) -> Point:
        return Point(a.x - b.x, a.y - b.y)

    edge_start, edge_end = edge

    ray_origin = ray.origin
    ray_vector = Point(math.cos(ray.direction), math.sin(ray.direction))  # unit vector

    edge_vector = subtract(edge_end, edge_start)
    origin_to_edge = subtract(edge_start, ray_origin)

    denominator = cross(ray_vector, edge_vector)

    # Parallel (or nearly parallel)
    if abs(denominator) < epsilon:
        return None

    # Solve:
    # ray_origin + t * ray_vector = edge_start + u * edge_vector
    t = cross(origin_to_edge, edge_vector) / denominator
    u = cross(origin_to_edge, ray_vector) / denominator

    # Valid only if intersection is:
    # - in front of the ray origin
    # - on the finite edge
    if t < -epsilon:
        return None

    if u < -epsilon or u > 1 + epsilon:
        return None

    intersection = Point(
        x=ray_origin.x + t * ray_vector.x,
        y=ray_origin.y + t * ray_vector.y,
    )

    # ray_vector is a unit vector, so t is already the distance
    ray_length = t

    return intersection, ray_length
