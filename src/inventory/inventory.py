def check_inventory(product_name, quantity):
    if quantity > 0:
        return f"{product_name} is available"
    return f"{product_name} is out of stock"
