# Task - 2: Using the Math Module for Calculations

import math

num = float(input("Enter a number: "))

if num >= 0:
    sqrt_value = math.sqrt(num)
    print(f"Square root: {sqrt_value}")
else:
    print("Square root: Not defined for negative numbers")

if num > 0:
    log_value = math.log(num)
    print(f"Logarithm: {log_value}")
else:
    print("Natural logarithm: Not defined for zero or negative numbers")

sin_value = math.sin(num)
print(f"Sine: {sin_value}")
