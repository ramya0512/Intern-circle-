
# Interactive Calculator & Unit Converter

def calculator():
    print("\n--- BASIC CALCULATOR ---")

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Choose operation (1-4): ")

    if choice == "1":
        print("Result:", num1 + num2)

    elif choice == "2":
        print("Result:", num1 - num2)

    elif choice == "3":
        print("Result:", num1 * num2)

    elif choice == "4":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Error! Cannot divide by zero.")

    else:
        print("Invalid choice!")


def currency_converter():
    print("\n--- CURRENCY CONVERTER ---")
    print("1. INR to USD")
    print("2. USD to INR")

    choice = input("Choose conversion: ")

    if choice == "1":
        amount = float(input("Enter INR amount: "))
        result = amount / 90
        print("USD:", round(result, 2))

    elif choice == "2":
        amount = float(input("Enter USD amount: "))
        result = amount * 90
        print("INR:", round(result, 2))

    else:
        print("Invalid choice!")


def km_to_miles():
    print("\n--- KM TO MILES ---")

    km = float(input("Enter kilometers: "))
    miles = km * 0.621371

    print("Miles:", round(miles, 2))


def celsius_to_fahrenheit():
    print("\n--- TEMPERATURE CONVERTER ---")

    celsius = float(input("Enter Celsius: "))
    fahrenheit = (celsius * 9/5) + 32

    print("Fahrenheit:", round(fahrenheit, 2))


def main():

    while True:

        print("\n================================")
        print(" INTERACTIVE CALCULATOR")
        print("       & UNIT CONVERTER")
        print("================================")

        print("1. Basic Calculator")
        print("2. Currency Converter")
        print("3. KM to Miles")
        print("4. Celsius to Fahrenheit")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        try:
            if choice == "1":
                calculator()

            elif choice == "2":
                currency_converter()

            elif choice == "3":
                km_to_miles()

            elif choice == "4":
                celsius_to_fahrenheit()

            elif choice == "5":
                print("Thank you for using our program!")
                break

            else:
                print("Invalid choice! Please select 1-5.")

        except ValueError:
            print("Invalid input! Please enter numbers only.")


main()

