import constants
import random
from naive_edge_scan import naive_edge_scan
from polygon_generation import generate_polygons
from ray_generation import generate_ray
from uniform_grid import uniform_grid

NUM_POLYGONS = 200000

def main():
    random.seed(constants.RANDOM_SEED)  # for reproducibility
    # generate scene
    polygons = generate_polygons(NUM_POLYGONS, constants.BOUNDING_BOX)
    rays = [generate_ray(constants.BOUNDING_BOX, polygons) for _ in range(5)]

    # run algorithms
    num_edges = sum([len(p.edges) for p in polygons])
    print(f'Total complexity of polygons: {num_edges}')
    print()
    print('Naive algorithm:')
    print(naive_edge_scan(polygons, rays, constants.BOUNDING_BOX))
    print()
    print('Uniform Grid algorithm:')
    print(uniform_grid(polygons, rays, constants.BOUNDING_BOX))


if __name__ == "__main__":
    main()
