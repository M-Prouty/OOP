class Point:
    def __init__(self, _x : float = 0.0, _y : float = 0.0) -> None:
        """
        Initializes an object of class Point
        """
        self._x = _x
        self._y = _y

    def get_x(self) -> float:
        """
        getter
        """
        return self._x
    
    def set_x(self, new_x : float) -> None:
        """
        setter
        """
        self._x = new_x

    def get_y(self) -> float:
        """
        getter
        """
        return self._y
    
    def set_y(self, new_y : float) -> None:
        """
        setter
        """
        self._y = new_y

    def __str__(self) -> str:
        """
        String representation
        """
        str_rep = f"({self._x}, {self._y})"
        return str_rep

class Circle:
    """
    Represents a simple circle
    """
    def __init__(self, _radius : float = 1.0, _center : Point | None = Point()) -> None:
        """
        Initializes an object of class Circle
        """
        self._radius = _radius
        self._center = _center
    
    def __str__(self):
        """
        String representation
        """
        str_rep = f"Circle centered at {self._center} with radius {self._radius}"
        return str_rep

def main():
    origin = Point()
    print(origin)
    point_one = Point(5.6, -54.7)
    print(point_one)
    circle_one = Circle(3.4)
    print(circle_one)
    circle_two = Circle(5.0, point_one)
    print(circle_two)
    circle_three = Circle()
    print(circle_three)

main()