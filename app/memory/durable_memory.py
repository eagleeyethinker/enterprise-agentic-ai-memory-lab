
import json, os

class DurableMemory:
    def __init__(self, file_path="audit_log.json"):
        self.file_path = file_path
        if not os.path.exists(file_path):
            with open(file_path, "w") as f:
                json.dump([], f)

    def log(self, record):
        with open(self.file_path, "r+") as f:
            data = json.load(f)
            data.append(record)
            f.seek(0)
            json.dump(data, f, indent=2)
