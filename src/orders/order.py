from src.inventory.inventory import reserve_inventory
from src.payments.payment import process_payment
from src.shipping.shipping import calculate_shipping


def create_order(product, quantity):
    return {
        "product": product,
        "quantity": quantity,
        "status": "Pending"
    }


def process_order(product, quantity, price, stock, distance):
    remaining_stock = reserve_inventory(stock, quantity)

    if isinstance(remaining_stock, str):
        return {"error": remaining_stock}

    subtotal = price * quantity

    shipping_cost = calculate_shipping(subtotal, distance)

    total_amount = subtotal + shipping_cost

    payment = process_payment(total_amount)

    return {
        "product": product,
        "quantity": quantity,
        "remaining_stock": remaining_stock,
        "shipping_cost": shipping_cost,
        "payment": payment,
        "status": "Confirmed"
    }
