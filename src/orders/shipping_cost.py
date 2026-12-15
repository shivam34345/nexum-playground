def calculate_shipping_cost(weight, distance):
    base_cost = 50
    weight_cost = weight * 5
    distance_cost = distance * 2
    return base_cost + weight_cost + distance_cost
