import json
import os

DB_FOLDER = "db"


class StorageEngine:
    """
    Very small storage layer that saves each table as a JSON file.

    File format:
    {
        "table_name": "students",
        "columns": ["id", "name"],
        "rows": [
            ["1", "Yash"],
            ["2", "Parth"]
        ]
    }
    """

    def __init__(self):
        if not os.path.exists(DB_FOLDER):
            os.makedirs(DB_FOLDER)

    def _table_path(self, table_name: str) -> str:
        safe_name = table_name.lower()
        return os.path.join(DB_FOLDER, f"{safe_name}.json")

    def table_exists(self, table_name: str) -> bool:
        return os.path.exists(self._table_path(table_name))

    def save_table(self, table_meta: dict) -> None:
        path = self._table_path(table_meta["table_name"])
        with open(path, "w", encoding="utf-8") as f:
            json.dump(table_meta, f, indent=4)

    def load_table(self, table_name: str):
        path = self._table_path(table_name)
        if not os.path.exists(path):
            return None
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def list_tables(self):
        if not os.path.exists(DB_FOLDER):
            return []
        tables = []
        for file in os.listdir(DB_FOLDER):
            if file.endswith(".json"):
                tables.append(file[:-5])  # remove .json
        return tables
    