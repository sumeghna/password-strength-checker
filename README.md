# Password Strength Checker

A Python command-line tool that rates how strong a password is and explains how to make it stronger.

## What it checks

- **Length:** longer passwords score higher (8+ characters, 12+ is better).
- **Character types:** lowercase letters, uppercase letters, numbers, and symbols.
- **Common passwords:** well-known weak passwords are rated very weak.

The password is never saved or sent anywhere. It's checked in memory and then discarded.

## Requirements

- Python 3.11 or newer
- No external libraries

## How to run

```bash
python main.py
```

Enter a password when prompted, and the tool shows its strength rating and tips to improve it.

## How to run the tests

```bash
python -m unittest test_checker.py
```

## Project structure

- `checker.py`: scoring logic
- `main.py`: command-line interface
- `test_checker.py`: unit tests
- `app.py`: web version (coming soon)

## What it checks

- **Length:** under 8 characters scores 0, 8 to 11 scores 1, and 12 or more scores 2.
- **Character types:** one point each for lowercase letters, uppercase letters, numbers, and symbols.
- **Common passwords:** a short list of well-known weak passwords is always rated "Very weak."
- **Rating:** the points are added up and mapped to Weak, Fair, Good, or Strong.
- **Tips:** the tool lists what's missing, such as length, character types, or a common password.

**Live demo:** https://password-strength-checker-izcqxauhzkh3tqeptub9jp.streamlit.app/