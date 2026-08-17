
# ============================================================
# Part A - Spot the Bug
# ============================================================

def add_item_bug(item, cart=[]):
    cart.append(item)
    return cart


print("Part A:")
print(add_item_bug("apple"))
print(add_item_bug("banana"))
print(add_item_bug("milk", cart=["bread"]))
print(add_item_bug("eggs"))



def add_item(item, cart=None):
    if cart is None:
        cart = []

    cart.append(item)
    return cart


print("\nPart B:")
print(add_item("apple"))
print(add_item("banana"))
print(add_item("milk", cart=["bread"]))
print(add_item("eggs"))


# ============================================================
# Part C - Complete Shopping Cart
# ============================================================

def create_cart(owner, discount=0):
    return {
        "owner": owner,
        "items": [],
        "discount": discount
    }


def add_to_cart(cart, name, price, qty=1):
    cart["items"].append({
        "name": name,
        "price": price,
        "qty": qty
    })


def update_price(price_tuple, new_price):
    try:
        price_tuple[0] = new_price
    except TypeError as e:
        print("Tuple modification error:", e)


def calculate_total(cart):
    total = 0

    for item in cart["items"]:
        total += item["price"] * item["qty"]

    discount_amount = total * cart["discount"] / 100
    final_total = total - discount_amount

    return final_total


# ============================================================
# Demonstration - Two Independent Carts
# ============================================================

cart1 = create_cart("Aarav", discount=10)
cart2 = create_cart("Rahul", discount=5)

add_to_cart(cart1, "Laptop", 50000, 1)
add_to_cart(cart1, "Mouse", 1000, 2)

add_to_cart(cart2, "Phone", 30000, 1)
add_to_cart(cart2, "Headphones", 2000, 1)

print("\nPart C:")

print("Cart 1:", cart1)
print("Cart 2:", cart2)

print("Cart 1 Total:", calculate_total(cart1))
print("Cart 2 Total:", calculate_total(cart2))


# Modify cart1 only
add_to_cart(cart1, "Keyboard", 2000, 1)

print("\nAfter modifying Cart 1:")
print("Cart 1:", cart1)
print("Cart 2:", cart2)


price_tuple = (1000, "Mouse")

print("\nTuple:", price_tuple)
update_price(price_tuple, 1500)


# ============================================================
# Discussion Points
# ============================================================

# 1. Why is discount=0 safe but cart=[] dangerous?
#
# discount=0 is safe because integers are immutable.
# The value 0 cannot be modified in place.
#
# cart=[] is dangerous because lists are mutable.
# The default list is created only once and is reused
# between function calls.


# 2. What is the difference between rebinding and mutating?
#
# Rebinding means assigning a variable to a new object.
#
# Example:
# x = [1, 2]
# x = [3, 4]
#
# The variable x now refers to a different list.
#
# Mutating means changing the existing object.
#
# Example:
# x = [1, 2]
# x.append(3)
#
# The original list itself has been changed.


# 3. Which are mutable?
#
# list  -> Mutable
# tuple -> Immutable
# dict  -> Mutable
# set   -> Mutable
# str   -> Immutable
# int   -> Immutable


# 4. When you pass a list into a function and modify it,
#    do changes reflect outside? Why?
#
# Yes. A list is mutable, and the function receives a reference
# to the same list object. Therefore, modifying the list inside
# the function also changes the original list outside the function.
#
# Example:
#
# def add_number(numbers):
#     numbers.append(10)
#
# values = [1, 2]
# add_number(values)
# print(values)
#
# Output:
# [1, 2, 10]