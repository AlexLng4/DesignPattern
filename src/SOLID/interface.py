from abc import ABC, abstractmethod

class Vehicle(ABC):

    def forward(self):
        pass
    def backward(self):
        pass
    def left(self):
        pass
    def right(self):
        pass


class Car(Vehicle):

    def __init__(self):
        # do something...
        pass
    def forward(self):
        print("Forward")
    def backward(self):
        print("Backward")
    def left(self):
        print("Left")
    def right(self):
        print("Back")

def Train(Vehicle):
    def forward(self):
        print("Forward")

    def backward(self):
        print("Backward")

    def left(self):
        raise Exception

    def right(self):
        raise Exception
# good code
class VehicleBase(ABC):

    def forward(self):
        pass
    def backward(self):
        pass

class VehicleComplex(VehicleBase):
    def left(self):
        pass
    def right(self):
        pass
class CarFix(VehicleBase, VehicleComplex):

    def forward(self):
        print("Forward")
    def backward(self):
        print("Backward")
    def left(self):
        print("Left")
    def right(self):
        print("Back")
class TrainFix(VehicleBase):
    def forward(self):
        print("Forward")
    def backward(self):
        print("Backward")


