import math
import random
from bounding_box import BoundingBox
from point import Point
from polygon import Polygon
from ray import Ray
from utils import orient

def _point_in_polygon(point: Point, polygon: Polygon) -> bool:
    for edge in polygon.edges:
        # edges are from vertices provided in counterclockwise order, so point inside polygon will create left hand turn with all edges
        orientation_test_result = orient(edge[0], edge[1], point)
        if orientation_test_result < 0:
            return False
    return True


def generate_ray(bounding_box: BoundingBox, polygons: list[Polygon]) -> Ray:
    """Generates a ray within a bounding box but not within any of the polygons"""
    origin = Point(random.uniform(bounding_box.x_min, bounding_box.x_max), random.uniform(bounding_box.y_min, bounding_box.y_max))

    # regenerate origin if it lies inside any of the generated polygons
    for polygon in polygons:
        if _point_in_polygon(origin, polygon):
            return generate_ray(bounding_box, polygons)

    return Ray(origin, random.uniform(0, 2*math.pi))
