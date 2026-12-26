import sys


def ft_inventory_system() -> None:
    if len(sys.argv) <= 1:
        return

    print("=== Inventory System Analysis ===\n")
    inventory: dict[str, int] = {}
    for args in sys.argv[1:]:
        try:
            arg = args.split(":")
            if len(arg) != 2:
                raise ValueError
        except ValueError:
            print(f"Error - invalid parameter '{args}'")
            continue

        try:
            key, value = arg
            qty = int(value)
            if qty <= 0:
                raise ValueError("Value must be more than 0")
        except ValueError as err:
            print(f"Quantity error for '{key}': {err}")
            continue

        if key in inventory:
            print(f"Redundant item '{key}' - discarding")
            continue

        inventory[key] = qty

    item_list = list(inventory.keys())
    total_qty = list(inventory.values())
    # item_list = list(dict.keys(inventory))
    # total_qty = list(dict.values(inventory))
    total_sum = sum(total_qty)

    print("Got inventory:", inventory)
    print("Item list:", item_list)
    print(f"Total quantity of the {len(item_list)} items:", total_sum)

    for item in inventory:
        percent = round(inventory[item] / total_sum * 100, 1)
        print(f"Item {item} represents {percent}%")

    abundant = item_list[0]
    for item in inventory:
        if inventory[item] > inventory[abundant]:
            abundant = item
    print(f"Item most abundant: {abundant} "
          f"with quantity {inventory[abundant]}")

    scarce = item_list[0]
    for item in inventory:
        if inventory[item] < inventory[scarce]:
            scarce = item
    print(f"Item least abundant: {scarce} "
          f"with quantity {inventory[scarce]}")

    inventory.update({"magic_item": 1})
    print("Updated inventory:", inventory)


if __name__ == "__main__":
    ft_inventory_system()
