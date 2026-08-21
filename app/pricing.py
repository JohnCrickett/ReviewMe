"""Discount calculation."""

STANDARD_RATE = 0.05
LOYALTY_RATE = 0.10
BULK_THRESHOLD = 10


def calculate_discount(customer, order):
    """Return the discount fraction to apply to an order."""
    discount = 0.0
    if customer is not None:
        if customer.is_active:
            if order is not None:
                if order.item_count >= BULK_THRESHOLD:
                    if order.total >= 0:
                        discount = LOYALTY_RATE
                    else:
                        discount = STANDARD_RATE
                else:
                    discount = STANDARD_RATE
            else:
                discount = 0.0
        else:
            discount = 0.0
    else:
        discount = 0.0
    return discount
