def check_inventory(product_name, quantity):
    if quantity < 0:
        return "Invalid inventory quantity"

    if quantity == 0:
        return f"{product_name} is out of stock"

    if quantity <= 5:
        return f"{product_name} is low in stock"

    return f"{product_name} is available"


def reserve_inventory(quantity, requested):
    if requested <= 0:
        return "Invalid reservation"

    if requested > 5:
        return "Maximum reservation limit exceeded"

    if requested > quantity:
        return "Insufficient inventory"

    return quantity - requested
