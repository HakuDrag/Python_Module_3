import sys


def convert() -> dict[str, int]:
    inventory: dict[str, int] = {}
    length = len(sys.argv)
    for i in range(1, length):
        param = sys.argv[i]
        if ":" not in param:
            print(f"Error - invalid parameter {sys.argv[i]}")
            continue
        key, raw_value = param.split(":", 1)
        if not key or not raw_value:
            print(f"Error - invalid parameter {sys.argv[i]}")
            continue
        try:
            value = int(raw_value)
        except ValueError as err:
            print(f"Quantity error for '{key}': {err}")
        else:
            if key in inventory:
                print(f"Redundant item {key} - discarding")
            else:
                inventory[key] = value
    return inventory


def main() -> None:
    print("=== Inventory System Analysis ===")
    convert()


if __name__ == "__main__":
    main()