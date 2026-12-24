# Python - Exception Handling

Functions that catch and raise exceptions in Python.

## Overview

This project focuses on understanding how Python handles
errors and exceptions during program execution.

Through practical exercises, I explored how to catch,
manage, and raise exceptions using `try`, `except`,
`finally`, and `raise`.

Exception handling helps programs respond to unexpected
situations without terminating unnecessarily.

## Project

- **Program:** Holberton School, Full-Stack Software Engineering
- **Topic:** try/except/finally and raise
- **Tools used:** Python 3

## Files

| File | Description |
|------|-------------|
| [`README.md`](./README.md) | Overview of this project |
| [`safe_print_list.py`](./safe_print_list.py) | Prints up to `x` elements of a list and returns the number printed |
| [`safe_print_integer.py`](./safe_print_integer.py) | Prints a value as an integer and returns `True` or `False` |
| [`safe_print_list_integers.py`](./safe_print_list_integers.py) | Prints the integers among the first `x` elements |
| [`safe_print_division.py`](./safe_print_division.py) | Divides two numbers and always prints the result |
| [`raise_exception.py`](./raise_exception.py) | Raises a `TypeError` |
| [`raise_exception_msg.py`](./raise_exception_msg.py) | Raises a `NameError` with a message |

## Usage

These files contain Python functions that can be imported
and executed from the project directory.

Example:

```bash
python3 -c "from safe_print_division import safe_print_division; safe_print_division(10, 0)"
```

This example demonstrates how exception handling manages
a division-by-zero situation.

## Learning Objectives

Through this project, I practiced:

- Understanding exceptions in Python.
- Identifying common Python errors.
- Using `try` blocks to execute potentially unsafe code.
- Catching exceptions with `except`.
- Understanding the purpose of `finally`.
- Raising exceptions using `raise`.
- Working with `TypeError` and `NameError`.
- Handling division-by-zero errors.
- Writing functions that respond safely to invalid input.
- Improving program reliability.

## Skills Practiced

- Python 3
- Exception handling
- `try` and `except`
- `finally`
- `raise`
- Error identification
- Input validation
- Function definitions
- Defensive programming
- Debugging
- Problem-solving

## What I Learned

This project helped me understand that errors are a
normal part of programming and that Python provides
tools to manage them effectively.

I practiced identifying situations where exceptions
might occur and using exception handling to prevent
unexpected program termination.

I also learned the difference between catching an
exception and deliberately raising one.

Using `try`, `except`, and `finally` helped me
understand how programs can respond to errors while
maintaining predictable behavior.

## Author

**Lea**

GitHub: [leanieves29](https://github.com/leanieves29)
