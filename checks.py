import sys

import store

results = []


def check(label, passed):
    if passed:
        print("PASS: " + label)
    else:
        print("FAIL: " + label)
    results.append(passed)


has_keys = all(
    "title" in p and "price" in p and "in_stock" in p for p in store.PRODUCTS
)
check("products have title, price, in_stock", len(store.PRODUCTS) >= 4 and has_keys)

cart = []
added = store.add_to_cart(cart, "Pen")
check("add_to_cart adds in-stock product", added == True and cart == ["Pen"])

cart = []
added = store.add_to_cart(cart, "Water Bottle")
check("add_to_cart refuses sold-out product", added == False and cart == [])

cart = []
store.add_to_cart(cart, "Pen")
store.add_to_cart(cart, "Notebook")
check("cart_total adds up prices", store.cart_total(cart) == 65)

check("SALE10 takes 10% off", store.apply_discount(100, "SALE10") == 90)

check("other code keeps total", store.apply_discount(100, "FREE") == 100)

if all(results):
    print("All checks passed")
else:
    print(str(results.count(False)) + " check(s) failed")
    sys.exit(1)
