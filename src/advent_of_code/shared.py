import math


class IVec2:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    def __repr__(self) -> str:
        return f"({self.x}, {self.y})"

    def __add__(self, other: "IVec2"):
        return IVec2(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "IVec2"):
        return IVec2(self.x - other.x, self.y - other.y)

    def __eq__(self, other: "IVec2", /) -> bool:  # pyright: ignore[reportIncompatibleMethodOverride]
        return self.x == other.x and self.y == other.y

    def manhattan(self, other: "IVec2") -> int:
        return abs(self.x - other.x) + abs(self.y - other.y)

    def euclidean(self, other: "IVec2") -> float:
        return math.sqrt(math.pow(other.x - self.x, 2) + math.pow(other.y - self.y, 2))
