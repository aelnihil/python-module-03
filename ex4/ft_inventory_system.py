import sys


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = dict()
    for item in sys.argv[1:]:
        parts: list[str] = item.split(":")
        if len(parts) != 2 or parts[0] == "":
            print(f"Error - invalid parameter '{item}'")
            continue
        key, value = parts
        if key in inventory:
            print(f"Redundant item '{key}' - discarding")
            continue
        try:
            quantity: int = int(value)
        except ValueError as e:
            print(f"Quantity error for '{key}': {e}")
            continue
        if quantity < 0:
            print(f"Quantity error for '{key}': cannot be negative")
            continue
        inventory.update({key: quantity})

    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    count: int = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {count}")
    for name in inventory.keys():
        percent: float = 0.0
        if count > 0:
            percent = round(inventory[name] / count * 100, 1)
        print(f"Item {name} represents {percent}%")
    if (len(inventory)):
        most: str = list(inventory.keys())[0]
        least: str = most
        for name in inventory.keys():
            if inventory[name] > inventory[most]:
                most = name
            if inventory[name] < inventory[least]:
                least = name
        print(f"Item most abundant: {most} with quantity {inventory[most]}")
        print(f"Item least abundant: {least} with quantity {inventory[least]}")
    new_item: str = "magic_item"
    while new_item in inventory:
        new_item += "_new"
    inventory.update({new_item: 1})
    print(f"Updated inventory: {inventory}")
