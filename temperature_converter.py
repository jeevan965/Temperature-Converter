
# Temperature Converter Project

# 1. Conversion Functions

# Fahrenheit conversion feature
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32


def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9


def celsius_to_kelvin(c):
    return c + 273.15


def kelvin_to_celsius(k):
    return k - 273.15


def fahrenheit_to_kelvin(f):
    return (f - 32) * 5/9 + 273.15


def kelvin_to_fahrenheit(k):
    return (k - 273.15) * 9/5 + 32


# 2. Main Program

while True:

    print("\n===== TEMPERATURE CONVERTER =====")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")
    print("5. Fahrenheit to Kelvin")
    print("6. Kelvin to Fahrenheit")
    print("7. Exit")

    # Get user choice

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Invalid choice! Enter a number.")
        continue

    # Check choice

    if choice == 7:
        print("Thank you for using Temperature Converter!")
        break

    if choice < 1 or choice > 7:
        print("Invalid choice! Try again.")
        continue

    # Get temperature input

    try:
        temp = float(input("Enter temperature: "))

    except ValueError:
        print("Please enter a valid number!")
        continue

    # Kelvin validation

    if choice in [4, 6] and temp < 0:
        print("Kelvin cannot be negative!")
        continue

    # Perform conversion

    if choice == 1:
        result = celsius_to_fahrenheit(temp)
        print(f"Result: {result:.2f} °F")

    elif choice == 2:
        result = fahrenheit_to_celsius(temp)
        print(f"Result: {result:.2f} °C")

    elif choice == 3:
        result = celsius_to_kelvin(temp)
        print(f"Result: {result:.2f} K")

    elif choice == 4:
        result = kelvin_to_celsius(temp)
        print(f"Result: {result:.2f} °C")

    elif choice == 5:
        result = fahrenheit_to_kelvin(temp)
        print(f"Result: {result:.2f} K")

    elif choice == 6:
        result = kelvin_to_fahrenheit(temp)
        print(f"Result: {result:.2f} °F")
