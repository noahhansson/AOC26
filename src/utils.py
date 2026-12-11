class Point:
    x: int
    y: int

    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __add__(self, other: "Point" | tuple[int, int]) -> "Point":
        if isinstance(other, tuple):
            if len(other) != 2:
                raise RuntimeError("Tuple length mismatch")
            other = Point(*other)
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Point" | tuple[int, int]) -> "Point":
        if isinstance(other, tuple):
            if len(other) != 2:
                raise RuntimeError("Tuple length mismatch")
            other = Point(*other)
        return Point(self.x - other.x, self.y - other.y)

    def __floordiv__(self, value: int) -> "Point":
        return Point(self.x // value, self.y // value)

    def __mul__(self, value: int) -> "Point":
        return Point(self.x * value, self.y * value)

    def __repr__(self):
        return f"P({self.x},{self.y})"

    def rotate(self, deg: int) -> "Point":
        deg = deg % 360
        if deg == 0:
            return self
        elif deg == 90:
            return Point(-self.y, self.x)
        elif deg == 180:
            return Point(-self.x, -self.y)
        elif deg == 270:
            return Point(self.y, -self.x)

    def __eq__(self, other: object) -> bool:
        if isinstance(other, Point):
            return (self.x == other.x) and (self.y == other.y)
        elif isinstance(other, tuple):
            return (len(other) == 2) and (self.x == other[0]) and (self.y == other[1])
        return False

    def __hash__(self):
        return hash((self.x, self.y))

    def __lt__(self, other: "Point") -> bool:
        return self.x < other.x
