"""
Write a program to simulate a roll of a die/dice a die has 6 face with
number 1 to 6 written on them the program should randomly print a number
between 1 and 6.
"""
import random

print("Welcome to the game of rolling a dice !")

while True:
    choice = input("Press 'Enter' to roll the dice or 'q' to quit: ")
    choice = choice.strip()
    if choice == 'q':
        print("Thank you for playing the game, bye!")
        break
    elif choice == '':
        number = random.randint(1, 6)
        print(f"Your5 number is {number}")
    else:
        print("Invalid input!!")


