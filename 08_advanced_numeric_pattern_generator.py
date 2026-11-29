"""Experiment 8: Advanced Numeric Pattern Generator"""

def main():
    n = int(input("Enter diamond size (1-9): "))
    if not 1 <= n <= 9:
        print("Please enter a size from 1 to 9.")
        return

    for row in range(1, n + 1):
        print(" " * (n - row) + " ".join(str(x) for x in range(1, row + 1)))
    for row in range(n - 1, 0, -1):
        print(" " * (n - row) + " ".join(str(x) for x in range(1, row + 1)))

if __name__ == "__main__":
    main()
