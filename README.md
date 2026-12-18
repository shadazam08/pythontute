# Python Assignments - Basic to Advanced (`pythontute`)

**Author:** Shad Azam\
**Repository:** [shadazam08/pythontute](https://github.com/shadazam08/pythontute)\
**Curriculum Scope:** 27 Modules • 60hr 26min (Basic Python to Advanced Applications)\
**License:** MIT License

___

## About This Repository

Welcome! This repository documents my hands-on coding journey and assignment solution as  I progress through a comprehensive **27-Module Python curriculum**-starting from core Python fundamentals and control structures to GUI development, PostgreSQL Database, data analysis, web frameworks (Django & Flask), Rest APIs, web scraping version, automation, and socket Programming.

### Who Is This For?

If you are learning Python or following a similar **Basic-to-Advanced Python roadmap**, you can use this repository as a structured reference:
1. **Check the Syllabus Roadmap** below to see the exact sequence of topics covered.
2. **Explore the Assignment Folders** corresponding to each module to practice problem-solving and review clean python implementations.

---

## Repository Structure

```text
pythontute/
├── Shad_Azam_Assignment_1/ 
├── Shad_Azam_Assignment_2/
├── Shad_Azam_Assignment_3/
├── Shad_Azam_Assignment_4/
├── main.py
└── README.md
```
---

## Completed Assignments - Breakdown

### Assignment 1: Basic Python Concepts (`Shad_Azam_Assignment_1`)

*Mapped to **Module 02: Python Basics***

* **Task 1 - Perform Basic Mathematical Operations:**
  * Takes two numbers as input from the user.
  * Performs **Addition**, **Subtraction**, **Multiplication**, and **Division**.
  * Displays the result of each operation clearly.
* **Task 2 - Create a Personalized Greeting:**
  * Takes the user's first name add last name as input.
  * Concatenates them into a full name and prints a personalized greeting message.
  
### Assignment 2: Control Structures in python (`Shad_Azam_Assignment_2/`)

*Mapped to **Module 03: Control Structures in Python***

* **Task 1 - Chek if a Number is Even or Odd:**
  * Accepts an integer input from the user.
  * uses an `if-else` conditional block to determine and display whether the number is even or odd.
* **Task 2 - Sum of Integers from 1 to 50 Using a Loop:**
  * Uses a `for` loop to iterate through numbers `1` to `50`.
  * Computes and display the cumulative sum(`1275`).

### Assignment 3: Function & Module in Python (`Shad_Azam_Assignment_3/`)
*Mapped to **Module 04: Function & Module in Python***

* **Task 1 - Calculate Factorial Using a Function:**
  * Define a function named `factorial` that takes a number as an argument and calculates its factorial using a loop or recursion.
  * Returns the calculated factorial.
  * Call the function with a simple number and print the output (e.g., for input `5`, the factorial is `120`).
* **Task 2 - SUsing the Math Module for Calculations:**
  * Asks the user for a number as input.
  * Uses Python's `math` module to calculate:
    * **Square root** of the number
    * **Natural logarithm** (log base *e*) of the number
    * **Sine** of the number (in radians)
  * Display the calculated results(e.g., for input `25`: Square root = `5.0`, Logarithm = `3.2188758248682006`, Sine = `-0.13235175009777303`).

### Assignment 4: Files, Exception, and Error in Python (`Shad_Azam_Assignment_4/`)
*Mapped to **Module 05: Files, Exception, and Error in Python***

  * **Task 1: Read a File and Handle Errors**
    * Opens and reads a text file named `sample.txt`.
    * Prints the content line by line.
    * Handles errors gracefully if the file does not exist (e.g., displaying an error message when `sample.txt` is not found).

* **Task 2: Write and Append Data to a File**
  * Takes user input and writes it to a fiole named `oputput.txt`.
  * Appends additional data to the same file.
  * Reads and displays the final content of `output.txt` (e.g., writing `Hello, Python!`, appending `Learning file handling file handling in python.` and printing the final content).
  
---

## How to Use & Run Locally

1. **Clone the repository:**
    ```bash
    git clone https://github.com/shadazam08/pythontute.git
    cd pythonetute
    ```
2. **Navigate to an assignment folder:**
    ```bash
    cd Shad_Azam_Assignment_1
    ```
3. **Run any task script:**
    ```bash
    python task1.py
    ```
---

## Git Workflow

* New assignments and updates are developed on feature/working branches (such as `dev`) and merged into `main` via Pull Requests.