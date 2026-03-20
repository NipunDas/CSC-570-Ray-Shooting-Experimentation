from point import Point

class BoundingBox:
    def __init__(self, x_min: float, x_max: float, y_min: float, y_max: float):
        self.x_min = x_min
        self.x_max = x_max
        self.y_min = y_min
        self.y_max = y_max
        self.width = x_max - x_min
        self.height = y_max - y_min

        self.left_edge = Point(x_min, y_min), Point(x_min, y_max)
        self.right_edge = Point(x_max, y_min), Point(x_max, y_max)
        self.bottom_edge = Point(x_min, y_min), Point(x_max, y_min)
        self.top_edge = Point(x_min, y_max), Point(x_max, y_max)
        self.edges = [self.left_edge, self.right_edge, self.bottom_edge, self.top_edge]

    def get_area(self) -> float:
        return self.width * self.height
    
    def point_in_box(self, point: Point) -> bool:
        return point.x >= self.x_min and point.x <= self.x_max and point.y >= self.y_min and point.y <= self.y_max
