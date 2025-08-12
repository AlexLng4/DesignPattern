# small adaptation

from abc import ABC, abstractmethod
from logging import Logger


class HasPerimeter(ABC):

    @abstractmethod
    def perimeter(self):
        pass

class HasArea(ABC):

    @abstractmethod
    def area(self):
        pass

class Drawable(ABC):

    @abstractmethod
    def draw(self):
        pass

class Circle(Drawable, HasArea, HasPerimeter):

    def __init__(self):
        ...

    def draw(self):
        print("Draw circle")
    def area(self):
        print("Calculate Area")
    def perimeter(self):
        print("Calculate perimeter")


class LineSegment(Drawable, HasPerimeter):
    """A 1D object — no enclosed area."""
    def __init__(self, length: float):
        self._length = length

    def draw(self):
        print(f"Drawing Line Segment of length {self._length}")

    def perimeter(self):
        return self._length


