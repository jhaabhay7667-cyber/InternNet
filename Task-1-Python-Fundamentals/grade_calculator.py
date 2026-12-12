
def get_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter marks for {subject} (0-100): "))

            if 0 <= marks <= 100:
                return marks
            else:
                print("Please enter marks between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter a number.")


def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def main():
    print("==== Student Grade Calculator ====")

    name = input("Enter student name: ")

    subjects = ["Maths", "Science", "English", "Hindi", "Computer"]
    marks_list = []

    for subject in subjects:
        marks = get_marks(subject)
        marks_list.append(marks)

    total = sum(marks_list)
    average = total / len(marks_list)
    grade = calculate_grade(average)

    print("\n==== Result ====")
    print(f"Name: {name}")
    print(f"Total Marks: {total} / 500")
    print(f"Average: {average:.2f}")
    print(f"Grade: {grade}")

    if grade == "F":
        print("Result: Fail - Need to work harder")
    else:
        print("Result: Pass - Good job")


if __name__ == "__main__":
    main()
