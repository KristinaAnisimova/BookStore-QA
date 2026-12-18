def cart_total(price, quantity):
    if price < 0 or quantity < 1:
        raise ValueError("Invalid price or quantity")
    return price * quantity
