"""Experiment 6: ATM Transaction Sequence Simulation"""

def main():
    balance = float(input("Enter opening balance (₹): "))
    if balance < 0:
        print("Opening balance cannot be negative.")
        return

    while True:
        print("\n1. Deposit\n2. Withdraw\n3. Check balance\n4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            amount = float(input("Deposit amount (₹): "))
            if amount > 0:
                balance += amount
                print("Deposit successful.")
            else:
                print("Amount must be positive.")
        elif choice == "2":
            amount = float(input("Withdrawal amount (₹): "))
            if amount <= 0:
                print("Amount must be positive.")
            elif amount > 20000:
                print("Maximum withdrawal per transaction is ₹20,000.")
            elif amount > balance:
                print("Insufficient balance.")
            else:
                balance -= amount
                print("Withdrawal successful.")
        elif choice == "3":
            print(f"Available balance: ₹{balance:.2f}")
        elif choice == "4":
            print("Thank you for using the ATM.")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
