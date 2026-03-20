from dataclasses import dataclass
from point import Point

@dataclass
class Ray:
    # (x, y) coordinates of ray origin
    origin: Point
    # float representing angle of ray in radians (counterclockwise from the positive x-axis)
    direction: float
