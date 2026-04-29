import sys
import os
from utilities import CsvHandler, JsonHandler, PickleHandler


def get_handler(filepath):
    """Ritorna l'oggetto corretto in base all'estensione del file"""
    ext = os.path.splitext(filepath)[1].lower()
    if ext == '.csv':
        return CsvHandler()
    elif ext == '.json':
        return JsonHandler()
    elif ext == '.pickle':
        return PickleHandler()
    return None


def main():

    if len(sys.argv) < 3:
        print("Error: Required Format -> python reader.py <src> <dst> <changes...>")
        return

    src = sys.argv[1]
    dst = sys.argv[2]
    changes = sys.argv[3:]

    # checking existing file
    if not os.path.isfile(src):
        print(f"Error: the file '{src}' does not exist.")
        print("File:")
        for file in os.listdir('.'):
            if os.path.isfile(file):
                print(f"- {file}")
        return

    # Loading File
    handler_src = get_handler(src)
    if not handler_src:
        print(f"Error: Source Format '{src}' not supported.")
        return

    try:
        handler_src.load(src)
    except Exception as e:
        print(f"Error loading file: {e}")
        return

    handler_src.apply_changes(changes)
    handler_src.display()

    # Saving
    handler_dst = get_handler(dst)
    if not handler_dst:
        print(f"Saving source format.")
        handler_dst = handler_src


    handler_dst.data = handler_src.data
    #test saving
    try:
        handler_dst.save(dst)
        print(f"\nFile Saved in: {dst}")
    except Exception as e:
        print(f"Error: File not saved {e}")


if __name__ == "__main__":
    main()