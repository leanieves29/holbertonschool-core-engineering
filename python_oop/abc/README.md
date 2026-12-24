# Python - Abstract Classes and Interfaces

Abstract base classes, duck typing, multiple inheritance, and mixins.

## Overview

This project focuses on understanding abstract classes,
interfaces, multiple inheritance, and mixins in Python.

Through practical exercises, I explored how abstract
base classes define common behavior, how inheritance
allows classes to share functionality, and how mixins
provide reusable methods.

The project also introduces duck typing and extending
Python's built-in data types.

## Project

- **Program:** Holberton School, Full-Stack Software Engineering
- **Topic:** ABC, abstractmethod, mixins, and extending built-in types
- **Tools used:** Python 3 (`abc`, `math`)

## Files

| File | Description |
|------|-------------|
| [`README.md`](./README.md) | Overview of this project |
| [`animals.py`](./animals.py) | Abstract `Animal` class with `Dog` and `Cat` implementations |
| [`shapes.py`](./shapes.py) | Abstract `Shape` class, `Circle`, `Rectangle`, and `shape_info()` |
| [`flyingfish.py`](./flyingfish.py) | `FlyingFish` inherits from `Fish` and `Bird` |
| [`dragon.py`](./dragon.py) | `Dragon` uses swimming and flying mixins |
| [`verboselist.py`](./verboselist.py) | A list subclass that prints messages when modified |

## Usage

Run the following command from the project directory:

```bash
python3 -c "from dragon import Dragon; Dragon().fly()"
```

This example imports the `Dragon` class and calls
its `fly()` method.

## Learning Objectives

Through this project, I practiced:

- Understanding abstract base classes (ABC).
- Defining abstract methods using `@abstractmethod`.
- Creating subclasses that implement abstract methods.
- Understanding polymorphism and duck typing.
- Working with multiple inheritance.
- Understanding Python's method resolution order (MRO).
- Using mixins to share functionality between classes.
- Extending Python's built-in data types.
- Organizing reusable object-oriented code.
- Improving code structure and maintainability.

## Skills Practiced

- Python 3
- Object-oriented programming (OOP)
- Abstract base classes
- Abstract methods
- Inheritance
- Multiple inheritance
- Polymorphism
- Duck typing
- Mixins
- Method resolution order (MRO)
- Built-in type extension
- Code reusability
- Problem-solving

## What I Learned

This project helped me understand how Python supports
flexible and reusable object-oriented programming.

I practiced using abstract classes to establish
common structures that subclasses must implement.

Working with multiple inheritance helped me
understand how a class can inherit behavior
from more than one parent class.

Mixins introduced a way to share specific
functionality across different classes
without duplicating code.

I also explored how Python allows developers
to extend built-in types, such as lists,
to introduce customized behavior.

These concepts strengthened my understanding
of how to design organized and maintainable
Python applications.

## Author

**Lea**

GitHub: [leanieves29](https://github.com/leanieves29)
