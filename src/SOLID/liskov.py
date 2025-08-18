class Order:
    def __init__(self, amount):
        self.amount = amount

    def process(self):
        print(f"Processing order for ${self.amount}")


class SpecialOrder(Order):
    def process(self):
        if self.amount < 100:
            raise ValueError("Special orders must be at least $100")
        print(f"Processing special order for ${self.amount}")

def handle_order(order: Order):
    order.process()

# Works with normal orders:
handle_order(Order(50))

# 💥 But if we swap in SpecialOrder:
# handle_order(SpecialOrder(50))  # Raises ValueError unexpectedly
# this implementation is bad, because the subclass should ensure the same functionality as the parent

class NewOrder:
    def __init__(self, amount):
        self.amount = amount

    def process(self):
        print(f"Processing order for ${self.amount}")

class NewSpecialOrder(NewOrder):
    def process(self):

        if self.amount < 100:
            print("Warning: Special orders must be at least $100. The order will be a normal one")
            super().process()
        else:
            print(f"Processing special order for ${self.amount}")

handle_order(NewOrder(50))

# 💥 But if we swap in SpecialOrder:
handle_order(NewSpecialOrder(50))  # Raises ValueError unexpectedly
# this implementation is bad, because the subclass should ensure the same functionality as the parent