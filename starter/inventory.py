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

    def __init__(self, product_name, stock, category):
        """Set up a new athletic product with its name, stock count, and category it falls under."""
        self.product_name = product_name
        self.stock = stock
        self.category = category
        # TODO: add your own parameters (self, plus each attribute you're
        # tracking) and store each one as self.whatever = whatever.
        pass

    def is_low_stock(self):
        """Return True if the product's stock is below 10. Otherwise, return False."""
        if self.stock < 10:
            return True
        else:
            return False      # TODO: return True or False. Your stakeholder didn't say what
        # "low" means, so decide, and write down the assumption in
        # REFLECTION.md's "Assumptions" section.
        pass

#item1 = AthleticWear("Running Shoes (M)", 48, "Footwear")
#item2 = AthleticWear("Yoga Mats", 9, "Equipment")
#item1.stock = 40
#print(item1.stock, item2.stock)

def read_batch_file(filepath):
    """Opens the batch file and returns its lines unchanged as a list of raw strings."""
    with open(filepath, "r", encoding="utf-8") as file:
        lines = file.readlines()
        return lines    # TODO: implement
    pass


def validate_line(line):
    """Returns a tuple of command values if valid, or None if the line is blank or invalid."""
    cleaned_line = line.strip()
    if cleaned_line == "":
        return None

    raw_parts = cleaned_line.split(",")
    parts = []
    for x in raw_parts:
        parts.append(x.strip())
    if len(parts) == 0:
        return None

    command = parts[0].upper()
    if command == "ADD":
        if len(parts) != 4:
            return None
        name = parts[1]
        category = parts[3]
        if name == "" or category == "":
            return None
        try:
            quantity = int(parts[2])
        except ValueError:
            return None
        if quantity < 0:
            return None
        return ("ADD", name, quantity, category)

    elif command == "REMOVE":
        if len(parts) != 3:
            return None
        name = parts[1]
        if name == "":
            return None
        try:
            quantity = int(parts[2])
        except ValueError:
            return None
        if quantity < 0:
            return None
        return ("REMOVE", name, quantity)

    elif command == "SEARCH":
        if len(parts) != 2:
            return None
        name = parts[1]
        if name == "":
            return None
        return ("SEARCH", name)
    else:
        return None


    # TODO: implement. One choice worth making on purpose: a quantity can
    # be present but not a number ("five"). Wrap int(quantity) in a
    # try/except ValueError. That asks Python "did this work?" instead
    # of trying to predict every way it could fail.
    pass


def process_transactions(lines):
    """Loop through batch lines, update AthleticWear for valid commands, print reasons for skipped lines."""
    items = []
    for line_num, raw_line in enumerate(lines, start=1):
        result = validate_line(raw_line)

        if result is None:
            print(f"Line {line_num} skipped: blank line, invalid format, or bad quantity.")
        else:
            command = result[0]
            name = result[1]
            existing_item = find_item(items, name)

            if command == "ADD":
                quantity = result[2]
                category = result[3]
                if existing_item is not None:
                    existing_item.stock += quantity
                else:
                    new_item = AthleticWear(name, quantity, category)
                    items.append(new_item)

            elif command == "REMOVE":
                quantity = result[2]
                if existing_item is None:
                    print(f"Line {line_num} skipped: cannot remove '{name} because it is not in inventory.")
                elif existing_item.stock < quantity:
                    print(f"Line {line_num} skipped: not enough '{name}' in stock.")
                else:
                    existing_item.stock -= quantity
            
            elif command == "SEARCH":
                if existing_item is not None:
                    print(f"Search result: {existing_item.product_name} ({existing_item.category}) - {existing_item.stock} in stock.")
                else:
                    print(f"Search result: '{name}' was not found in inventory.")

    return items
    # TODO: implement. Loop over the lines, apply each valid one to your
    # collection of items, and print a specific message for each line
    # you skip. Return the collection at the end. The full inventory
    # printout is print_summary's job, not this function's.
    pass


def find_item(items, name):
    """Search inventory for an item that matches the name provided."""
    # TODO: implement
    target = name.strip().lower()
    for x in items:
        if x.product_name.strip().lower() == target:
            return x
        return None
    pass


def export_to_json(items, filepath="inventory.json"):
    """Turn each AthleticWear object in items into a dictionary and save the list to a JSON file."""
    inventory_data = []
    for x in items:
        item_dict = {
            "product_name": x.product_name,
            "stock": x.stock,
            "category": x.category
        }
        inventory_data.append(item_dict)
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(inventory_data, file, indent=4)
    # TODO: implement
    pass


def print_summary(items):
    """Print every item in inventory, as well as those below stock."""
    print("\n--- Current Inventory Summary ---")
    if len(items) == 0:
        print("No items in inventory.")
    else:
        for x in items:
            print(f"- {x.product_name} ({x.category}): {x.stock} in stock.")
    print("\n--- Low Stock Items (Below 10) ---")
    low_stock = False
    for x in items:
        if x.is_low_stock():
            print(f"- {x.product_name} ({x.category}): {x.stock} remaining")
            low_stock = True
    if not low_stock:
        print("No low stock items.")
    # TODO: implement. This one only prints, so it doesn't need to return
    # anything.
    pass


# TODO: point this at the data file for the scenario you chose.
lines = read_batch_file("data/athletic_transactions.txt")
items = process_transactions(lines)
print_summary(items)
export_to_json(items)
