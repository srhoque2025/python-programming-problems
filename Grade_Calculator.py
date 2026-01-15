def calculate_grade(percentage):
    if percentage >= 90:
        return 'A+'
    elif percentage >= 80:
        return 'A'
    elif percentage >= 70:
        return 'B'
    elif percentage >= 60:
        return 'C'
    elif percentage >= 50:
        return 'D'
    else:
        return 'F'


def main():
    print("=== Grade Calculator ===")

    num_subjects = int(input("Enter number of subjects: "))
    total_marks = 0

    for i in range(num_subjects):
        mark = float(input(f"Enter marks for subject {i + 1}: "))
        total_marks += mark

    percentage = total_marks / (num_subjects * 100) * 100
    grade = calculate_grade(percentage)

    print("\n--- Result ---")
    print(f"Total Marks: {total_marks} / {num_subjects * 100}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")


if __name__ == "__main__":
    main()