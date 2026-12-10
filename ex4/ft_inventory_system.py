import sys


def convert() -> dict:
    length = len(sys.argv)
    for i in range(1, length):
        if ":" not in sys.argv[i]:
            print(f"Error - invalid parameter {sys.argv[i]}")
        
        

def main() -> None:
    print("=== Inventory System Analysis ===")
    convert()

    

if __name__ == "__main__":
    main()
