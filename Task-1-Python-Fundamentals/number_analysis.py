
def is_even(number: int) -> bool:
    return number % 2 == 0


def is_prime(number: int) -> bool:
    if number <= 1:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False

    return True


def calculate_factorial(number: int) -> int:
    if number < 0:
        raise ValueError("Factorial is not possible for negative numbers.")

    factorial = 1

    for i in range(1, number + 1):
        factorial *= i

    return factorial


def analyze_numbers(numbers: list[int]) -> tuple:
    if not numbers:
        raise ValueError("Please enter at least one number.")

    unique_numbers = set(numbers)

    total = sum(numbers)
    average = total / len(numbers)

    return (
        max(numbers),
        min(numbers),
        average,
        sorted(unique_numbers)
    )


def get_number() -> int:
    while True:
        try:
            return int(input("Enter a number: "))
        except ValueError:
            print("Invalid input! Please enter a whole number.")


def main():
    while True:
        print("\n====== NUMBER ANALYSIS TOOL ======")
        print("1. Even or Odd Check")
        print("2. Prime Number Check")
        print("3. Factorial Calculator")
        print("4. Analyze Multiple Numbers")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            number = get_number()

            if is_even(number):
                print(number, "is an Even number.")
            else:
                print(number, "is an Odd number.")

        elif choice == "2":
            number = get_number()

            if is_prime(number):
                print(number, "is a Prime number.")
            else:
                print(number, "is not a Prime number.")

        elif choice == "3":
            number = get_number()

            try:
                result = calculate_factorial(number)
                print(f"Factorial of {number} is {result}")

            except ValueError as error:
                print("Error:", error)

        elif choice == "4":
            try:
                numbers = input(
                    "Enter numbers separated by spaces: "
                )

                number_list = [
                    int(value) for value in numbers.split()
                ]

                maximum, minimum, average, unique = (
                    analyze_numbers(number_list)
                )

                print("\n====== ANALYSIS RESULT ======")
                print("Maximum Number:", maximum)
                print("Minimum Number:", minimum)
                print(f"Average: {average:.2f}")
                print("Unique Numbers:", unique)

            except ValueError:
                print("Invalid input! Please enter whole numbers.")

        elif choice == "5":
            print("Thank you for using Number Analysis Tool!")
            break

        else:
            print("Invalid choice! Please select 1 to 5.")


if __name__ == "__main__":
    main()
