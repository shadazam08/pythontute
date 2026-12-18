# Task - 1: Calculate Factorial Using a Function

def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    if n == 1 or n == 0:
        return 1
    else:
        return n * factorial(n - 1)

num = int(input("Enter a number: "))
if num < 0:
    print(f"{factorial(num)}")
else:
    print(f"Factorial of {num} is: {factorial(num)}")