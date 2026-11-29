"""Experiment 4: Retail Billing with Multiple Discount Rules"""

def main():
    count = int(input("Enter number of items: "))
    if count <= 0:
        print("Enter at least one item.")
        return

    subtotal = 0
    for i in range(count):
        print(f"\nItem {i + 1}")
        name = input("Name: ")
        price = float(input("Unit price (₹): "))
        quantity = int(input("Quantity: "))
        if price < 0 or quantity < 0:
            print("Price and quantity cannot be negative.")
            return
        line_total = price * quantity
        subtotal += line_total
        print(f"{name}: ₹{line_total:.2f}")

    discount_rate = 0.10 if subtotal >= 5000 else 0.05 if subtotal >= 2000 else 0
    discount = subtotal * discount_rate
    taxable_amount = subtotal - discount
    tax = taxable_amount * 0.05
    total = taxable_amount + tax

    print("\n--- Retail Bill ---")
    print(f"Subtotal : ₹{subtotal:.2f}")
    print(f"Discount : ₹{discount:.2f} ({discount_rate * 100:.0f}%)")
    print(f"Tax (5%) : ₹{tax:.2f}")
    print(f"Amount due: ₹{total:.2f}")

if __name__ == "__main__":
    main()
