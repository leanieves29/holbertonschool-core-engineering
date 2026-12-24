#!/usr/bin/env python3
"""Module that defines a list that reports its changes."""


class VerboseList(list):
    """List that prints a message when it is modified."""

    def append(self, item):
        """Add an item and report it."""
        super().append(item)
        print(f"Added [{item}] to the list.")

    def extend(self, items):
        """Add several items and report how many."""
        super().extend(items)
        print(f"Extended the list with [{len(items)}] items.")

    def remove(self, item):
        """Report and remove an item."""
        print(f"Removed [{item}] from the list.")
        super().remove(item)

    def pop(self, index=-1):
        """Report and pop the item at index."""
        item = self[index]
        print(f"Popped [{item}] from the list.")
        return super().pop(index)
