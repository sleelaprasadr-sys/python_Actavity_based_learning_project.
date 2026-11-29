"""Experiment 3: Employee Payroll and Deduction Analysis"""

def main():
    name = input("Employee name: ")
    basic = float(input("Basic salary (₹): "))
    overtime_hours = float(input("Overtime hours: "))
    incentive = float(input("Incentive (₹): "))

    if min(basic, overtime_hours, incentive) < 0:
        print("Salary, overtime, and incentive cannot be negative.")
        return

    hra = basic * 0.20
    travel_allowance = basic * 0.10
    overtime_pay = overtime_hours * 200
    gross = basic + hra + travel_allowance + overtime_pay + incentive
    deduction = gross * 0.05
    net = gross - deduction

    print("\n--- Payroll Summary ---")
    print("Employee       :", name)
    print(f"Basic salary   : ₹{basic:.2f}")
    print(f"HRA            : ₹{hra:.2f}")
    print(f"Travel allowance: ₹{travel_allowance:.2f}")
    print(f"Overtime pay   : ₹{overtime_pay:.2f}")
    print(f"Incentive      : ₹{incentive:.2f}")
    print(f"Gross salary   : ₹{gross:.2f}")
    print(f"Deduction (5%) : ₹{deduction:.2f}")
    print(f"Net salary     : ₹{net:.2f}")

if __name__ == "__main__":
    main()
