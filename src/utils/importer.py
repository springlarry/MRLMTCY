
import csv
import os

class BOMImporter:
    def __init__(self):
        pass

    def import_csv(self, filepath):
        """
        Reads a CSV file and returns a list of component dictionaries.
        Expected columns: RefDes, PartNumber, Environment, Quality, Temperature, [Specific Params...]
        """
        components = []
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"File not found: {filepath}")

        with open(filepath, mode='r', encoding='utf-8-sig') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                # Clean keys (strip spaces)
                clean_row = {k.strip(): v.strip() for k, v in row.items() if k}
                components.append(clean_row)
        return components
