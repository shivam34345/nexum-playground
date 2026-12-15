def calculate_shipping(order_amount, distance):
    if order_amount >= 1000:
        return 0

    if distance <= 10:
        return 50

    if distance <= 50:
        return 100

    return 200


def estimate_delivery(distance):
    if distance <= 10:
        return "Same day delivery"

    if distance <= 50:
        return "2 days delivery"

    return "5 days delivery"
