from src.orders.order import process_order


def checkout(product, quantity, price, stock, distance):
    result = process_order(
        product,
        quantity,
        price,
        stock,
        distance
    )

    if "error" in result:
        return result

    return {
        "message": "Checkout successful",
        "order": result
    }
