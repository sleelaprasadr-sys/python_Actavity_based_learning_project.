"""Experiment 7: Student Performance Trend Analysis"""

def main():
    n = int(input("Enter number of students: "))
    if n <= 0:
        print("Number of students must be positive.")
        return

    for _ in range(n):
        name = input("\nStudent name: ")
        exam1 = [float(input(f"Exam 1, subject {i + 1}: ")) for i in range(3)]
        exam2 = [float(input(f"Exam 2, subject {i + 1}: ")) for i in range(3)]

        if any(m < 0 or m > 100 for m in exam1 + exam2):
            print("Marks must be between 0 and 100.")
            continue

        avg1 = sum(exam1) / 3
        avg2 = sum(exam2) / 3
        trend = "Improved" if avg2 > avg1 else "Declined" if avg2 < avg1 else "Unchanged"
        performance = "Excellent" if avg2 >= 75 else "Good" if avg2 >= 50 else "Needs Improvement"

        print(f"\n{name}: Exam 1 average = {avg1:.2f}%")
        print(f"Exam 2 average = {avg2:.2f}%")
        print(f"Trend: {trend}")
        print(f"Category: {performance}")

if __name__ == "__main__":
    main()
