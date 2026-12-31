from .checkout import checkout


def place_order():
    return checkout(100, 3)


if __name__ == "__main__":
    print(place_order())
