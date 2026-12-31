from .pricing import calculate_price, apply_discount
from .payment import process_payment


def checkout(price, quantity):
    total = calculate_price(price, quantity)
    final_amount = apply_discount(total)

    return process_payment(final_amount)
