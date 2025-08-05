def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def celsius_to_kelvin(c):
    return c + 273.15

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def fahrenheit_to_kelvin(f):
    return (f - 32) * 5/9 + 273.15

def kelvin_to_celsius(k):
    return k - 273.15

def kelvin_to_fahrenheit(k):
    return (k - 273.15) * 9/5 + 32

def show_menu():
    print("\nTemperature Converter")
    print("---------------------")
    print("1. Celsius to Fahrenheit")
    print("2. Celsius to Kelvin")
    print("3. Fahrenheit to Celsius")
    print("4. Fahrenheit to Kelvin")
    print("5. Kelvin to Celsius")
    print("6. Kelvin to Fahrenheit")
    print("7. Exit")

def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-7): ")

        if choice == '1':
            c = float(input("Enter temperature in Celsius: "))
            print(f"Fahrenheit: {celsius_to_fahrenheit(c):.2f}")
        elif choice == '2':
            c = float(input("Enter temperature in Celsius: "))
            print(f"Kelvin: {celsius_to_kelvin(c):.2f}")
        elif choice == '3':
            f = float(input("Enter temperature in Fahrenheit: "))
            print(f"Celsius: {fahrenheit_to_celsius(f):.2f}")
        elif choice == '4':
            f = float(input("Enter temperature in Fahrenheit: "))
            print(f"Kelvin: {fahrenheit_to_kelvin(f):.2f}")
        elif choice == '5':
            k = float(input("Enter temperature in Kelvin: "))
            print(f"Celsius: {kelvin_to_celsius(k):.2f}")
        elif choice == '6':
            k = float(input("Enter temperature in Kelvin: "))
            print(f"Fahrenheit: {kelvin_to_fahrenheit(k):.2f}")
        elif choice == '7':
            print("Exiting the converter. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()