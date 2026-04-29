import csv
import json
import pickle

class FileHandler:
    def __init__(self):
        self.data = []

    def apply_changes(self, changes):
        """Apply using coordinate X, Y, value"""
        for change in changes:
            parts = change.split(',')
            if len(parts) == 3:
                try:
                    col = int(parts[0])
                    row = int(parts[1])
                    new_value = parts[2]

                    if 0 <= row < len(self.data) and 0 <= col < len(self.data[row]):
                        self.data[row][col] = new_value
                    else:
                        print(f"Error: Coordinate {col},{row} out fo range.")
                except ValueError:
                    print(f"Error: Invalid number format in '{change}'.")
            else:
                print(f"Errore: Invalid format for '{change}'.")

    def display(self):
        for row in self.data:
            print(",".join(map(str, row)))

class CsvHandler(FileHandler):
    def load(self, path):
        with open(path, 'r', newline='') as f:
            self.data = list(csv.reader(f))

    def save(self, path):
        with open(path, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerows(self.data)

class JsonHandler(FileHandler):
    def load(self, path):
        with open(path, 'r') as f:
            self.data = json.load(f)

    def save(self, path):
        with open(path, 'w') as f:
            json.dump(self.data, f, indent=4)

class PickleHandler(FileHandler):
    def load(self, path):
        with open(path, 'rb') as f:
            self.data = pickle.load(f)

    def save(self, path):
        with open(path, 'wb') as f:
            pickle.dump(self.data, f)