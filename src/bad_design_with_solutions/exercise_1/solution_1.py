

# Refactoring the bad example:
from abc import ABC, abstractmethod

class ShapeInterface(ABC):

    @abstractmethod
    def get_type(self):
        pass

    @abstractmethod
    def draw(self):
        pass

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Circle(ShapeInterface):

    def __init__(self, radius):
        self.radius = radius

    def get_type(self):
        return "Circle"

    def draw(self):
        print(f"Drawing Circle with radius {self.radius}")

    def area(self):
        return 3.14159 * self.radius * self.radius

    def perimeter(self):
        return 2 * 3.14159 * self.radius

class Rectangle(ShapeInterface):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def get_type(self):
        return Rectangle

    def draw(self):
        print(f"Drawing Rectangle with width {self.width} and height {self.height}")

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

class Square(ShapeInterface):
    def __init__(self, side):
        self.side = side

    def get_type(self):
        return "Square"

    def draw(self):
        print(f"Drawing Square with side {self.side}")

    def area(self):
        return self.side * self.side

    def perimeter(self):
        return 4 * self.side

class Database(ABC):
    @abstractmethod
    def save_to_database(self, shape):
        pass

class MongoDb(Database):
    def __init__(self):
        self._db_connection = "DatabaseConnectionObject"

    def save_to_database(self, shape: ShapeInterface):
        print(f"Saving shape ({shape.get_type()}) to database with {self._db_connection}")

def factory_create_shapes(shape):
    mongo_db = MongoDb()
    if shape == 'circle':
        circle = Circle()
        mongo_db.save_to_database(circle)






