from .calculator import add, subtract


def calculate():
    total = add(10, 20)
    difference = subtract(20, 10)

    return total, difference


if __name__ == "__main__":
    print(calculate())
