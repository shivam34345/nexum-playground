from .calculator import calculate_sum, subtract


def calculate():
    total = calculate_sum(10, 20)
    difference = subtract(20, 10)

    return total, difference


if __name__ == "__main__":
    print(calculate())
