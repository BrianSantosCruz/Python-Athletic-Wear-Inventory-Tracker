"""
Command-line inventory tracker -- you choose the scenario.

See ../PROJECT_OVERVIEW.md to pick your stakeholder and data file. Design your own
class for one inventory item, based on what *your* stakeholder needs.
There's no single right set of attributes, and that's on purpose.

Run it from your repo's top folder (not from inside this folder):
    python3 starter/inventory.py
Before your final push you'll rename this folder to analysis/.
"""
import json


class AthleticWear:
    """Represents the name and quantity of an athletic product in store."""

    def __init__(self, product_name, stock):
        """Set up a new athletic product with its name and stock count."""
        self.product_name = product_name
        self.stock = stock
        # TODO: add your own parameters (self, plus each attribute you're
        # tracking) and store each one as self.whatever = whatever.
        pass

    def is_low_stock(self):
        """Return True if the product's stock is below 10. Otherwise, return False."""
        return self.stock < 10      # TODO: return True or False. Your stakeholder didn't say what
        # "low" means, so decide, and write down the assumption in
        # REFLECTION.md's "Assumptions" section.
        pass

#item1 = AthleticWear("Running Shoes (M)", 48)
#item2 = AthleticWear("Yoga Mats", 9)
#item1.stock = 40
#print(item1.stock, item2.stock)

def read_batch_file(filepath):
    """Read the batch file at `filepath` and return a list of its lines
    (strings), unchanged. Deciding whether a line is usable happens in
    validate_line(), not here."""
    with open(filepath, "r") as file:
        lines = file.readlines()
        return lines    # TODO: implement
    pass


def validate_line(line):
    """TODO: write your own docstring. What makes an ADD, REMOVE, or
    SEARCH line valid? What do you return for a valid line, and what for
    an invalid one?"""
    cleaned_line = line.strip()
    if not cleaned_line:
        return None

    parts = [part.strip() for part in cleaned_line.split(",")]
    command = parts[0].upper()
    if command == "ADD":
        if len(parts) != 4 or not parts[1] or not parts[3]:
            return None
        try:
            quantity = int(parts[2])
            if quantity < 0:
                return None
        except ValueError:
            return None
        return ("ADD", parts[1], quantity, parts[3])

    elif command == "REMOVE":
        if len(parts) != 3 or not parts[1]:
            return None
        try:
            quantity = int(parts[2])
            if quantity < 0:
                return None
        except ValueError:
            return None
        return ("REMOVE", parts[1], quantity)

    elif command == "SEARCH":
        if len(parts) != 2 or not parts[1]:
            return None
        return ("SEARCH", parts[1])
    return None


    # TODO: implement. One choice worth making on purpose: a quantity can
    # be present but not a number ("five"). Wrap int(quantity) in a
    # try/except ValueError. That asks Python "did this work?" instead
    # of trying to predict every way it could fail.
    pass


def process_transactions(lines):
    """TODO: write your own docstring."""
    # TODO: implement. Loop over the lines, apply each valid one to your
    # collection of items, and print a specific message for each line
    # you skip. Return the collection at the end. The full inventory
    # printout is print_summary's job, not this function's.
    pass


def find_item(items, name):
    """TODO: write your own docstring."""
    # TODO: implement
    pass


def export_to_json(items, filepath="inventory.json"):
    """TODO: write your own docstring. json.dump can't write your objects
    directly, so turn each one into a dict first."""
    # TODO: implement
    pass


def print_summary(items):
    """TODO: write your own docstring."""
    # TODO: implement. This one only prints, so it doesn't need to return
    # anything.
    pass


# TODO: point this at the data file for the scenario you chose.
lines = read_batch_file("data/____________.txt")
items = process_transactions(lines)
print_summary(items)
export_to_json(items)
