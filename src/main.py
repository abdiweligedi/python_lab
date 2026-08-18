from utils import square, is_even, celsius_to_fahrenheit

def main():
    number = float(input("Enter a number: "))

    print(f"Square: {square(number)}")
    print(f"Even: {is_even(number)}")
    print(f"Fahrenheit: {celsius_to_fahrenheit(number)}")

if __name__ == "__main__":
    main()