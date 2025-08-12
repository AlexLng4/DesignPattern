# Exercise 1 – “The Shape That Knows Too Much (Python Nightmare Edition)

# The bad example:

class Shape:
    def __init__(self, type, radius=0, width=0, height=0, side=0):
        self.type = type
        self.radius = radius
        self.width = width
        self.height = height
        self.side = side
        self._db_connection = "DatabaseConnectionObject"  # private? kinda...

    def draw(self):
        if self.type == "Circle":
            print(f"Drawing Circle with radius {self.radius}")
        elif self.type == "Rectangle":
            print(f"Drawing Rectangle with width {self.width} and height {self.height}")
        elif self.type == "Square":
            print(f"Drawing Square with side {self.side}")
        else:
            raise ValueError("Unknown shape type")

    def area(self):
        if self.type == "Circle":
            return 3.14159 * self.radius * self.radius
        elif self.type == "Rectangle":
            return self.width * self.height
        elif self.type == "Square":
            return self.side * self.side
        else:
            raise ValueError("Unknown shape type")

    # Totally unrelated but dumped here anyway
    def save_to_database(self):
        print(f"Saving shape ({self.type}) to database with {self._db_connection}")

    # Fake polymorphism with a bad hack
    def perimeter(self):
        if self.type == "Circle":
            return 2 * 3.14159 * self.radius
        elif self.type == "Rectangle":
            return 2 * (self.width + self.height)
        elif self.type == "Square":
            return 4 * self.side
        else:
            return None