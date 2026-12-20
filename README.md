# Password Strength Checker

A Python-based password strength checker that evaluates password composition using five criteria and assigns a score from 0–5 based on the requirements met.

## Project Overview

This project was developed to evaluate password composition through a set of predefined requirements. It provides users with feedback on their passwords and encourages the use of longer passwords containing a variety of character types.

## Password Requirements

The program evaluates passwords using five criteria:

1. **Length:** At least 15 characters.
2. **Uppercase Characters:** At least 3 uppercase letters.
3. **Lowercase Characters:** At least 3 lowercase letters.
4. **Numbers:** At least 3 numerical digits.
5. **Special Characters:** At least 3 non-alphanumeric characters.

## Scoring System

Each requirement contributes one point to the overall score.

| Score | Classification |
|---|---|
| 5/5 | Strong |
| 3–4/5 | Solid |
| 0–2/5 | Weak |

The program provides feedback based on the score and allows users to create another password if all five requirements are not met.

## Technologies Used

- Python
- String manipulation
- Conditional statements
- Functions

## How to Run

1. Make sure Python is installed.
2. Download or clone this repository.
3. Open a terminal in the project directory.
4. Run the following command:

```bash
python password_checker.py
```


## Limitations

This program evaluates password composition based on its five predefined criteria. A score of 5/5 indicates that all requirements have been satisfied, but it does not guarantee that a password is unpredictable or resistant to every form of guessing.

The program is an educational password-composition checker and is not intended to replace a comprehensive authentication security system.

## Author

Created as an independent Python programming project.
