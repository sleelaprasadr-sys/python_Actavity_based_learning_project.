"""Experiment 10: Student Marks Matrix Analysis"""

def main():
    students = ["Student 1", "Student 2", "Student 3"]
    subjects = ["Subject 1", "Subject 2", "Subject 3"]
    matrix = []

    for student in students:
        print(f"\nEnter marks for {student}:")
        row = [float(input(f"{subject}: ")) for subject in subjects]
        if any(mark < 0 or mark > 100 for mark in row):
            print("Marks must be between 0 and 100.")
            return
        matrix.append(row)

    totals = [sum(row) for row in matrix]
    averages = [total / len(subjects) for total in totals]
    topper_index = max(range(len(students)), key=lambda i: averages[i])

    print("\n--- Student Performance ---")
    for i, student in enumerate(students):
        print(f"{student}: Total = {totals[i]:.1f}, Average = {averages[i]:.2f}%")

    print(f"\nTopper: {students[topper_index]} ({averages[topper_index]:.2f}%)")
    print("\nSubject averages:")
    for j, subject in enumerate(subjects):
        subject_average = sum(matrix[i][j] for i in range(len(students))) / len(students)
        print(f"{subject}: {subject_average:.2f}%")

if __name__ == "__main__":
    main()
