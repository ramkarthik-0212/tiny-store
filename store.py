PRODUCTS = [
    {"title": "Notebook", "price": 45, "in_stock": True},
    {"title": "Pen", "price": 20, "in_stock": True},
    {"title": "Water Bottle", "price": 250, "in_stock": False},
    {"title": "Backpack", "price": 899, "in_stock": True},
    {"title": "Pencil","price": 10,"in_stock": True}
]


def add_to_cart(cart, title):
    for product in PRODUCTS:
        if product["title"] == title:
            if product["in_stock"]:
                cart.append(product["title"])
                return True
            return False
    return False


def cart_total(cart):
    total = 0
    for title in cart:
        for product in PRODUCTS:
            if product["title"] == title:
                total += product["price"]
    return total


def apply_discount(total, code):
    if code == "SALE10":
        return round(total * 0.9, 2)
    return total
