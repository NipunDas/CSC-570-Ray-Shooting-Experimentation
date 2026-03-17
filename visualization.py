import matplotlib.pyplot as plt
from polygon_generation import generate_polygons

def plot_polygons(polygons: list[list[tuple[float, float]]]):
    """Given a list of polygons (each of which is a list of vertices), plot them"""
    for polygon in polygons:
        # append first value of list to end of list to create a closed loop for plotting
        x_vals = [point[0] for point in polygon] + [polygon[0][0]]
        y_vals = [point[1] for point in polygon] + [polygon[0][1]]
        plt.plot(x_vals, y_vals)
    plt.gca().set_aspect('equal')
    plt.savefig('./polygons.png')


if __name__ == "__main__":
    # plot some polygons
    polygons = generate_polygons(50, 0, 10, 0, 10)
    plot_polygons(polygons)
