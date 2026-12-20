# Name: Aniket Kumar
# ERP: RU-25-10191
# Unit: 2
# Question: 2.1 - Modular Retail Inventory & Billing System

import math
from datetime import datetime

import billing_utils as bu

inventory = {
    "P101": {"name": "Notebook", "price": 60.0, "stock": 100, "category": "Stationery"},
    "P102": {"name": "Pen Pack", "price": 120.0, "stock": 50, "category": "Stationery"},
    "P201": {"name": "Rice 5kg", "price": 450.0, "stock": 30, "category": "Grocery"},
    "P202": {"name": "Olive Oil", "price": 780.0, "stock": 15, "category": "Grocery"},
    "P301": {"name": "Headphones", "price": 1999.0, "stock": 8, "category": "Electronics"},
    "P302": {"name": "Power Bank", "price": 1499.0, "stock": 10, "category": "Electronics"},
}

promo_items = {"P102", "P202", "P302"}
cart = []  # list of (code, qty)


def show_inventory():
    print(f"\n{'Code':<7}{'Name':<14}{'Category':<13}{'Price':>9}{'Stock':>7}")
    print("-" * 50)
    for code, d in inventory.items():
        print(f"{code:<7}{d['name']:<14}{d['category']:<13}{d['price']:>9.2f}{d['stock']:>7}")


def add_to_cart():
    code = input("Product code: ").strip().upper()
    if code not in inventory:
        print("  Invalid product code.")
        return
    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("  Quantity must be a number.")
        return
    if qty <= 0 or qty > inventory[code]["stock"]:
        print(f"  Invalid quantity (available stock: {inventory[code]['stock']}).")
        return
    cart.append([code, qty])
    inventory[code]["stock"] -= qty
    print(f"  Added {qty} x {inventory[code]['name']}")


def checkout():
    if not cart:
        print("Cart is empty.")
        return
    subtotal = sum(inventory[c]["price"] * q for c, q in cart)
    discount = subtotal * bu.get_discount_rate(subtotal)
    taxable = subtotal - discount
    gst = bu.calculate_gst(taxable)
    total = math.ceil(taxable + gst)  # round up to next rupee

    purchased_codes = {c for c, _ in cart}
    purchased_categories = {inventory[c]["category"] for c in purchased_codes}
    promo_bought = purchased_codes & promo_items
    promo_missed = promo_items - purchased_codes

    print("\n" + "=" * 52)
    print("                 INVOICE")
    print("  Date/Time:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("=" * 52)
    print(f"{'Item':<16}{'Qty':>5}{'Rate':>10}{'Amount':>12}")
    for code, qty in cart:
        d = inventory[code]
        print(f"{d['name']:<16}{qty:>5}{d['price']:>10.2f}{d['price'] * qty:>12.2f}")
    print("-" * 52)
    print(f"{'Subtotal':<31}{bu.format_money(subtotal):>21}")
    print(f"{'Discount':<31}{'-' + bu.format_money(discount):>21}")
    print(f"{'GST (18%)':<31}{bu.format_money(gst):>21}")
    print(f"{'GRAND TOTAL':<31}{bu.format_money(total):>21}")
    print("=" * 52)
    print("Unique categories purchased:", sorted(purchased_categories))
    print("Promo items bought         :", sorted(promo_bought) or "None")
    print("Promo items not yet bought :", sorted(promo_missed) or "None")
    cart.clear()


def main():
    while True:
        print("\n1. Show inventory  2. Add to cart  3. Checkout  4. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            show_inventory()
        elif ch == "2":
            add_to_cart()
        elif ch == "3":
            checkout()
        elif ch == "4":
            print("Thank you!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
