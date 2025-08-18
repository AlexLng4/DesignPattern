from abc import ABC, abstractmethod
# anti pattern: Dependent Object
class Sausage:
    def eat(self):
        print("The sausage is being eaten.")

class Cat:
    def __init__(self, name: str):
        self.name = name

    def eat(self, sausage):
        sausage.eat()

Cat("Tom").eat(Sausage())  # Output: The sausage is being eaten.

# good pattern: Independent Object
class Food(ABC):

    @abstractmethod
    def eat(self):
        pass

class Sausage(Food):
    def eat(self):
        print("The sausage is being eaten.")

class Cat:
    def __init__(self, name: str):
        self.name = name

    def eat(self, food: Food):
        food.eat()

Cat("Tom").eat(Sausage())  # Output: The sausage is being eaten.