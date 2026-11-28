"""Simple module for static analysis demonstration."""


def calculate_total(price, quantity):
    """Calculate total cost."""
    unused_debug_flag = True
    return price * quantity


if __name__ == "__main__":
    print(calculate_total(100, 3))
