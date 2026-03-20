import constants
import math
import matplotlib.pyplot as plt
import random
from bounding_box import BoundingBox
from polygon import Polygon
from polygon_generation import generate_polygons
from ray import Ray
from ray_generation import generate_ray

NUM_POLYGONS = 50
OUTPUT_FILE = './scene.png'

def plot_scene(polygons: list[Polygon], ray: Ray, bounding_box: BoundingBox):
    """Given a list of polygons and a ray, plot them"""
    # plot bounding box
    box_x_vals = [bounding_box.x_min, bounding_box.x_max, bounding_box.x_max, bounding_box.x_min, bounding_box.x_min]
    box_y_vals = [bounding_box.y_min, bounding_box.y_min, bounding_box.y_max, bounding_box.y_max, bounding_box.y_min]
    plt.plot(box_x_vals, box_y_vals, color='Black')

    # plot polygons
    for polygon in polygons:
        # append first value of list to end of list to create a closed loop for plotting polygon edges
        x_vals = [point.x for point in polygon.vertices] + [polygon.vertices[0].x]
        y_vals = [point.y for point in polygon.vertices] + [polygon.vertices[0].y]
        plt.plot(x_vals, y_vals)
    
    # plot ray
    dx = math.cos(ray.direction)
    dy = math.sin(ray.direction)
    plt.quiver(ray.origin.x, ray.origin.y, dx, dy, angles='xy', scale_units='xy', scale=1, color='Red')

    # ensure scaling for x and y are equivalent
    plt.gca().set_aspect('equal')
    # save image
    plt.savefig(OUTPUT_FILE)


if __name__ == '__main__':
    random.seed(constants.RANDOM_SEED)  # for reproducibility
    polygons = generate_polygons(NUM_POLYGONS, constants.BOUNDING_BOX)
    ray = generate_ray(constants.BOUNDING_BOX, polygons)
    plot_scene(polygons, ray, constants.BOUNDING_BOX)
    print(f'Scene plotted in output file: {OUTPUT_FILE}')
