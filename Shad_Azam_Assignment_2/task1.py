# Task - 1: Check if a number is Even or Odd

while True:
    input_number = input("Enter a number: ")

    if input_number.isdigit():
        if int(input_number) % 2 == 0:
            print(f"{input_number} is an even")
        else :
            print(f"{input_number} is an odd")
        break
    else:
        print("Error! Only numbers are allowed. Try again.")
