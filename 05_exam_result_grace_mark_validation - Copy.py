"""Experiment 5: Examination Result and Grace-Mark Validation"""

def main():
    marks = [float(input(f"Enter marks for subject {i + 1}: ")) for i in range(3)]
    if any(mark < 0 or mark > 100 for mark in marks):
        print("Marks must be between 0 and 100.")
        return

    failed = [i for i, mark in enumerate(marks) if mark < 40]
    if len(failed) == 1 and 40 - marks[failed[0]] <= 5:
        index = failed[0]
        marks[index] = 40
        print(f"Grace marks applied to subject {index + 1}.")

    print("\nFinal marks:", ", ".join(f"{m:.1f}" for m in marks))
    if all(mark >= 40 for mark in marks):
        print("Result: PASS")
    else:
        print("Result: FAIL")
    print(f"Average: {sum(marks) / len(marks):.2f}%")

if __name__ == "__main__":
    main()
