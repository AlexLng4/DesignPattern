class Order:

    def __init__(self, shipping, product):
        self.shipping = shipping
        self.product = product

    def getTotal(self):
        pass

    def getTotalWeight(self):
        pass

    def getShippingType(self):
        pass

    def shipping(self, product):
        if product == 'ground':
            if self.getTotal() > 100:
                return ()
            return max(10, self.getTotalWeight())
        if product == 'air':
            return max(10, self.getTotalWeight()*3)

# quick solution -> Strategy pattern
from abc import ABC, abstractmethod
class Shipping(ABC):

    @abstractmethod
    def getCost(self):
        pass
class Ground(Shipping):

    def getCost(self):
        pass

class Air(Shipping):

    def getCost(self):
        pass

# this two class will be injected into the Order (not the best way)