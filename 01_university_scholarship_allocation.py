"""Experiment 1: University Scholarship Allocation"""

def main():
    n = int(input("Enter number of students: "))
    records = []

    for _ in range(n):
        name = input("\nStudent name: ")
        marks = [float(input(f"Enter marks in subject {i + 1} (0-100): ")) for i in range(3)]
        attendance = float(input("Enter attendance percentage: "))
        income = float(input("Enter annual family income (₹): "))
        percentage = sum(marks) / 3

        eligible = (
            all(mark >= 60 for mark in marks)
            and percentage >= 75
            and attendance >= 75
            and income <= 250000
        )
        records.append((name, percentage, eligible))

    eligible_students = sorted(
        [r for r in records if r[2]], key=lambda r: r[1], reverse=True
    )

    print("\n--- Scholarship Results ---")
    if eligible_students:
        for rank, (name, percentage, _) in enumerate(eligible_students, 1):
            print(f"{rank}. {name} - {percentage:.2f}%")
    else:
        print("No students qualified for the scholarship.")

if __name__ == "__main__":
    main()
