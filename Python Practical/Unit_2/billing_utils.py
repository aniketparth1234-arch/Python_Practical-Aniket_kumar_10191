# Name: Aniket Kumar
# Roll Number (ERP): RU-25-10191
# Unit: 2
# Question: 2.1 - helper module (billing_utils.py)

GST_RATE = 0.18


def get_discount_rate(subtotal):
    """Tiered discount based on subtotal."""
    if subtotal >= 5000:
        return 0.15
    if subtotal >= 2000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def calculate_gst(amount, rate=GST_RATE):
    return amount * rate


def format_money(value):
    return f"Rs. {value:,.2f}"
