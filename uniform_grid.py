import math
import time
from bounding_box import BoundingBox
from point import Point
from polygon import Polygon
from ray import Ray
from utils import ray_intersects_edge

def _process_ray(num_cells_x: int, num_cells_y: int,
                 cell_side_length: float, polygon_table: list[list[list[int] | None]],
                 polygons: list[Polygon], ray: Ray, bounding_box: BoundingBox) -> tuple[int, Point]:
    # determine where the ray starts
    ray_curr_cell_x = math.floor((ray.origin.x - bounding_box.x_min) / cell_side_length)
    ray_curr_cell_y = math.floor((ray.origin.y - bounding_box.y_min) / cell_side_length)

    # iterate through the cells until the polygon is found or we run out of cells
    tested_polygons: set[int] = set()

    while ray_curr_cell_x >= 0 and ray_curr_cell_x < num_cells_x and ray_curr_cell_y >= 0 and ray_curr_cell_y < num_cells_y:
        cell_x_min = bounding_box.x_min + (ray_curr_cell_x * cell_side_length)
        cell_x_max = min(bounding_box.x_min + ((ray_curr_cell_x + 1) * cell_side_length), bounding_box.x_max)
        cell_y_min = bounding_box.y_min + (ray_curr_cell_y * cell_side_length)
        cell_y_max = min(bounding_box.y_min + ((ray_curr_cell_y + 1) * cell_side_length), bounding_box.y_max)
        cell_bounding_box = BoundingBox(cell_x_min, cell_x_max, cell_y_min, cell_y_max)
        polygons_to_check = polygon_table[ray_curr_cell_x][ray_curr_cell_y]
        polygon_intersected = -1
        intersection_point = None
        distance = -1

        if polygons_to_check is not None:
            for p_idx in polygons_to_check:
                if p_idx not in tested_polygons:
                    ray_intersects_polygon_in_any_cell = False
                    poly_intersection_point = None
                    poly_intersection_distance = -1
                    for edge in polygons[p_idx].edges:
                        res = ray_intersects_edge(ray, edge)
                        if res is not None:
                            ray_intersects_polygon_in_any_cell = True
                            # validate intersection happens inside cell
                            if (cell_bounding_box.point_in_box(res[0])
                                and (poly_intersection_distance == -1 or res[1] < poly_intersection_distance)):
                                poly_intersection_point = res[0]
                                poly_intersection_distance = res[1]

                    if not ray_intersects_polygon_in_any_cell:
                        tested_polygons.add(p_idx)
                    
                    if poly_intersection_point is not None and (distance == -1 or poly_intersection_distance < distance):
                        intersection_point = poly_intersection_point
                        polygon_intersected = p_idx
                        distance = poly_intersection_distance
        
        if intersection_point is not None:
            return (polygon_intersected, intersection_point)
        
        # determine next cell based on which cell edges are intersected
        top_res = ray_intersects_edge(ray, cell_bounding_box.top_edge)
        bottom_res = ray_intersects_edge(ray, cell_bounding_box.bottom_edge)
        left_res = ray_intersects_edge(ray, cell_bounding_box.left_edge)
        right_res = ray_intersects_edge(ray, cell_bounding_box.right_edge)
        
        max_dist = -1
        max_dist_idx = []
        for i, res in enumerate([top_res, bottom_res, left_res, right_res]):
            if res is not None:
                if res[1] > max_dist:
                    max_dist = res[1]
                    max_dist_idx = [i]
                elif res[1] == max_dist:
                    max_dist_idx.append(i)
        
        for i in max_dist_idx:
            if i == 0:
                # top
                ray_curr_cell_y += 1
            elif i == 1:
                # bottom
                ray_curr_cell_y -= 1
            elif i == 2:
                # left
                ray_curr_cell_x -= 1
            else:
                # right
                ray_curr_cell_x += 1
    
    # failed to find a polygon, fall back to checking cell walls
    for box_edge in bounding_box.edges:
        res = ray_intersects_edge(ray, box_edge)
        if res is not None:
            return (-1, res[0])


def uniform_grid(polygons: list[Polygon], rays: list[Ray], bounding_box: BoundingBox) -> list[tuple[int, Point]]:
    """
    Partitions bounding box into uniform cells and only examines polygons in cells that the ray goes through

    Returns the index of the polygon intersected (or -1 in case of bounding box), as well as the intersection point
    """
    preprocess_start_time = time.perf_counter()
    # compute cell size to get roughly 1 polygon per cell on average
    cell_area = bounding_box.get_area() / len(polygons)
    cell_side_length = math.sqrt(cell_area)
    num_cells_x = math.ceil(bounding_box.width / cell_side_length)
    num_cells_y = math.ceil(bounding_box.height / cell_side_length)

    # build table of polygons per cell
    polygon_table: list[list[list[int] | None]] = [[None for _ in range(num_cells_y)] for _ in range(num_cells_x)]

    for i, polygon in enumerate(polygons):
        polygon_x_vals = [v.x for v in polygon.vertices]
        polygon_y_vals = [v.y for v in polygon.vertices]
        min_x = min(polygon_x_vals)
        max_x = max(polygon_x_vals)
        min_y = min(polygon_y_vals)
        max_y = max(polygon_y_vals)
        starting_x_cell = math.floor((min_x - bounding_box.x_min) / cell_side_length)
        ending_x_cell = math.floor((max_x - bounding_box.x_min) / cell_side_length)
        starting_y_cell = math.floor((min_y - bounding_box.y_min) / cell_side_length)
        ending_y_cell = math.floor((max_y - bounding_box.y_min) / cell_side_length)

        for x in range(starting_x_cell, ending_x_cell + 1):
            for y in range(starting_y_cell, ending_y_cell + 1):
                if polygon_table[x][y] is None:
                    polygon_table[x][y] = [i]
                else:
                    polygon_table[x][y].append(i)
    
    preprocess_end_time = time.perf_counter()
    print(f'Preprocessing time: {preprocess_end_time - preprocess_start_time} seconds')

    results = []
    times = []
    for ray in rays:
        start_time = time.perf_counter()
        results.append(_process_ray(num_cells_x, num_cells_y, cell_side_length,
                                    polygon_table, polygons, ray, bounding_box))
        end_time = time.perf_counter()
        times.append(end_time - start_time)
    
    print(f'Average query time: {sum(times) / len(times)} seconds')
    return results
