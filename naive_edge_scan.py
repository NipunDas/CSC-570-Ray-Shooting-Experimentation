import time
from bounding_box import BoundingBox
from point import Point
from polygon import Polygon
from ray import Ray
from utils import ray_intersects_edge

def naive_edge_scan(polygons: list[Polygon], rays: list[Ray], bounding_box: BoundingBox) -> list[tuple[int, Point]]:
    """
    Scans each edge of each polygon/overall bounding box to determine the first intersection

    Returns the index of the polygon intersected (or -1 in case of bounding box), as well as the intersection point
    """
    print('Preprocesing time: 0 seconds')
    results = []
    times = []
    for ray in rays:
        start_time = time.perf_counter()
        polygon_intersected = -1
        intersection_point = None
        distance = -1

        for box_edge in bounding_box.edges:
            res = ray_intersects_edge(ray, box_edge)
            if res is not None:
                intersection_point = res[0]
                distance = res[1]
        
        for i, polygon in enumerate(polygons):
            for edge in polygon.edges:
                res = ray_intersects_edge(ray, edge)
                if res is not None and res[1] < distance:
                    polygon_intersected = i
                    intersection_point = res[0]
                    distance = res[1]
        
        results.append((polygon_intersected, intersection_point))
        end_time = time.perf_counter()
        times.append(end_time - start_time)
    
    print(f'Average query time: {sum(times) / len(times)} seconds')
    return results
                