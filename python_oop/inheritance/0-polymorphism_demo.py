#!/usr/bin/env python3
"""Module that demonstrates inheritance and polymorphism."""


class Animal:
    """Base class for animals."""

    def speak(self):
        """Return a generic sound."""
        return "Some sound"


class Dog(Animal):
    """Dog class that inherits from Animal."""

    def speak(self):
        """Return the dog's sound."""
        return "Woof"


class Cat(Animal):
    """Cat class that inherits from Animal."""

    def speak(self):
        """Return the cat's sound."""
        return "Meow"


animals = [Dog(), Cat(), Dog()]

for animal in animals:
    print(animal.speak())

dog = Dog()

print(isinstance(dog, Dog))
print(isinstance(dog, Animal))
print(issubclass(Dog, Animal))
