from abc import ABC, abstractmethod

class ProductInterface(ABC):

    @abstractmethod
    def get_price(self):
        pass


class Product(ProductInterface):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def get_price(self):
        return self.price


class ProductBundle(ProductInterface):
    def __init__(self, name):
        self.name = name
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def get_price(self):
        total = 0
        for p in self.products:
            total += p.get_price()
        return total

def calculate_price(list_of_product):
    return sum(p.get_price() for p in list_of_product)

phone = Product("Smartphone", 500)
case = Product("Case", 20)
charger = Product("Charger", 25)

# Bundle
bundle = ProductBundle("Phone Starter Pack")
bundle.add_product(phone)
bundle.add_product(case)
bundle.add_product(charger)

# Nested Bundle
holiday_bundle = ProductBundle("Holiday Special")
holiday_bundle.add_product(bundle)
holiday_bundle.add_product(Product("Gift Card", 50))

list_of_products = [bundle, holiday_bundle]
print(calculate_price(list_of_products))




