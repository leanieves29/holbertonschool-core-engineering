# Python - Inheritance

Shape classes that reuse code from a base class.

## Overview

This project focuses on understanding inheritance
and code reuse in Python's object-oriented programming.

Through practical exercises, I explored how classes
can inherit attributes and methods from other classes,
extend existing functionality, and override methods
to provide specialized behavior.

The project demonstrates inheritance relationships
using geometric shapes such as rectangles and squares.

## Project

- **Program:** Holberton School, Full-Stack Software Engineering
- **Topic:** Inheritance, `super()`, and method overriding
- **Tools used:** Python 3

## Files

| File | Description |
|------|-------------|
| [`README.md`](./README.md) | Overview of this project |
| [`0-polymorphism_demo.py`](./0-polymorphism_demo.py) | Demonstrates method overriding, polymorphism, `isinstance()` and `issubclass()` |
| [`base_geometry.py`](./base_geometry.py) | Defines `BaseGeometry` with `area()` and `integer_validator()` |
| [`1-rectangle.py`](./1-rectangle.py) | Defines `Rectangle`, which inherits from `BaseGeometry` |
| [`2-rectangle.py`](./2-rectangle.py) | Adds `area()` and `__str__` to `Rectangle` |
| [`1-square.py`](./1-square.py) | Defines `Square`, which inherits from `Rectangle` |
| [`2-square.py`](./2-square.py) | Adds a custom `__str__` method to `Square` |

## Usage

Run the following command from the project directory:

```bash
python3 -c "print(__import__('2-square').Square(4))"
```

This example imports the `Square` class from
`2-square.py`, creates an instance with size `4`,
and prints its string representation.

## Learning Objectives

Through this project, I practiced:

- Understanding inheritance in Python.
- Creating base classes and subclasses.
- Reusing attributes and methods from parent classes.
- Understanding the purpose of `super()`.
- Overriding methods in subclasses.
- Implementing data validation.
- Working with geometric classes.
- Understanding inheritance relationships.
- Using special methods such as `__str__`.
- Organizing reusable object-oriented code.

## Skills Practiced

- Python 3
- Object-oriented programming (OOP)
- Inheritance
- Base classes
- Subclasses
- Method overriding
- `super()`
- Encapsulation
- Data validation
- Instance methods
- Special methods
- Code reusability
- Problem-solving

## What I Learned

This project helped me understand how inheritance
allows Python classes to share and reuse functionality.

I practiced creating subclasses that extend
the behavior of existing classes without
duplicating code.

Working with rectangles and squares helped
me visualize how inheritance relationships
connect different classes.

I also explored how method overriding allows
subclasses to customize inherited behavior.

Using `super()` introduced me to the importance
of accessing functionality defined in parent
classes.

These concepts strengthened my understanding
of how object-oriented programming supports
organized, reusable, and maintainable code.

## Author

**Lea**

GitHub: [leanieves29](https://github.com/leanieves29)
