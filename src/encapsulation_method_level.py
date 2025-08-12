class Order:
    def __init__(self, country):
        self.country = country
        self.lineItems = []

    def add_item(self, item):
        self.lineItems.append(item)


# anti-pattern function
def get_total_order(order):

    total = 0
    for item in order.lineItems:
        total += item.price * item.quantity

    if "US" == order.country:
        total += total* 0.07  # 7% tax for US orders
    elif order.country == "EU":
        total += total * 0.2

# good pattern method
def get_tax(country):
    if country == "US":
        return 0.07  # 7% tax for US orders
    elif country == "EU":
        return 0.2  # 20% tax for EU orders
    else:
        return 0.0  # No tax for other countries

def get_price_order(order):
    total = 0
    for item in order.lineItems:
        total += item.price * item.quantity
    total += total * get_tax(order.country)
    return total