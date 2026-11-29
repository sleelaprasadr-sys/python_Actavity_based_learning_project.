"""Experiment 2: Progressive Electricity Billing"""

def calculate_bill(units):
    if units < 0:
        raise ValueError("Units cannot be negative.")

    if units <= 100:
        energy_charge = units * 1.50
    elif units <= 200:
        energy_charge = 100 * 1.50 + (units - 100) * 2.50
    else:
        energy_charge = 100 * 1.50 + 100 * 2.50 + (units - 200) * 4.00

    fixed_charge = 50
    surcharge = energy_charge * 0.05 if units > 300 else 0
    return energy_charge, fixed_charge, surcharge, energy_charge + fixed_charge + surcharge

def main():
    units = float(input("Enter electricity units consumed: "))
    try:
        energy, fixed, surcharge, total = calculate_bill(units)
        print(f"\nEnergy charge : ₹{energy:.2f}")
        print(f"Fixed charge  : ₹{fixed:.2f}")
        print(f"Surcharge     : ₹{surcharge:.2f}")
        print(f"Total bill    : ₹{total:.2f}")
    except ValueError as error:
        print("Error:", error)

if __name__ == "__main__":
    main()
