raise Exception("Intentional Failure Demo")
def multiply(num1, num2):
    return num1 * num2

if __name__ == "__main__":
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    result = multiply(num1, num2)

    print("Multiplication Result:", result)
