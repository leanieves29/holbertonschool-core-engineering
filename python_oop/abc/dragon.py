#!/usr/bin/env python3
"""Module that defines a Dragon class using mixins."""


class SwimMixin:
    """Mixin that adds swimming."""

    def swim(self):
        """Print a swimming message."""
        print("The creature swims!")


class FlyMixin:
    """Mixin that adds flying."""

    def fly(self):
        """Print a flying message."""
        print("The creature flies!")


class Dragon(SwimMixin, FlyMixin):
    """Dragon that can swim, fly and roar."""

    def roar(self):
        """Print a roaring message."""
        print("The dragon roars!")
