### devmanager/storage/json_storage.py
import json
import os

class JSONStorage:
    def __init__(self, filename):
        self.filename = filename
        if not os.path.exists(self.filename):
            with open(self.filename, 'w') as f:
                json.dump([], f)

    def load_all(self):
        with open(self.filename, 'r') as f:
            return json.load(f)

    def save(self, item):
        data = self.load_all()
        data.append(item)
        with open(self.filename, 'w') as f:
            json.dump(data, f, indent=2)

    def overwrite(self, items):
        with open(self.filename, 'w') as f:
            json.dump(items, f, indent=2)

    def next_id(self):
        data = self.load_all()
        return max((item['id'] for item in data), default=0) + 1