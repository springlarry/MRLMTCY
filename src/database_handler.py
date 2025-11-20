
import json
import os

class PartDatabase:
    def __init__(self, db_path=None):
        if db_path is None:
            # Default to the JSON file in src/data/parts_db.json
            # __file__ is src/database_handler.py
            current_dir = os.path.dirname(os.path.abspath(__file__))
            db_path = os.path.join(current_dir, 'data', 'parts_db.json')

        self.db_path = db_path
        self.data = self._load_db()

    def _load_db(self):
        if not os.path.exists(self.db_path):
            print(f"Warning: DB file not found at {self.db_path}")
            return {}
        try:
            with open(self.db_path, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading database: {e}")
            return {}

    def get_part(self, part_number):
        """
        Retrieves part parameters by Part Number.
        Returns None if not found.
        """
        return self.data.get(part_number)
