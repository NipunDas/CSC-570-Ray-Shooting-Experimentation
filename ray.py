from dataclasses import dataclass

@dataclass
class Ray:
    # (x, y) coordinates of ray origin
    origin: tuple[float, float]
    # (dx, dy) representing ray direction
    direction: tuple[float, float]
