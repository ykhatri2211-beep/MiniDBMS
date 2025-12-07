from typing import List, Optional

from storage import StorageEngine


class MiniDB:
    """
    A tiny JSON-based DBMS that supports a few SQL-like commands.
    """

    def __init__(self):
        self.storage = StorageEngine()

    # ---------- Helper methods ----------

    def _normalize_columns(self, columns: List[str]) -> List[str]:
        return [c.strip() for c in columns if c.strip()]

    # ---------- DDL: CREATE ----------

    def create_table(self, table_name: str, columns: List[str]) -> str:
        if self.storage.table_exists(table_name):
            return f"❌ Table '{table_name}' already exists."

        columns = self._normalize_columns(columns)
        if not columns:
            return "❌ At least one column is required."

        meta = {
            "table_name": table_name,
            "columns": columns,
            "rows": []
        }
        self.storage.save_table(meta)
        return f"✅ Table '{table_name}' created with columns {columns}."

    # ---------- DML: INSERT ----------

    def insert_into(self, table_name: str, values: List[str]) -> str:
        table = self.storage.load_table(table_name)
        if table is None:
            return f"❌ Table '{table_name}' does not exist."

        columns = table["columns"]
        if len(values) != len(columns):
            return f"❌ Expected {len(columns)} values, got {len(values)}."

        row = [v.strip() for v in values]
        table["rows"].append(row)
        self.storage.save_table(table)
        return f"✅ Inserted 1 row into '{table_name}'."

    # ---------- DML: SELECT ----------

    def select_all(self, table_name: str, selected_cols: Optional[List[str]] = None) -> str:
        table = self.storage.load_table(table_name)
        if table is None:
            return f"❌ Table '{table_name}' does not exist."

        cols = table["columns"]
        rows = table["rows"]

        if selected_cols is None or selected_cols == ["*"]:
            selected_cols = cols
        else:
            selected_cols = self._normalize_columns(selected_cols)
            for col in selected_cols:
                if col not in cols:
                    return f"❌ Unknown column '{col}'."

        col_indices = [cols.index(c) for c in selected_cols]

        header = " | ".join(selected_cols)
        sep = "-" * len(header)
        lines = [header, sep]

        for row in rows:
            line = " | ".join(str(row[idx]) for idx in col_indices)
            lines.append(line)

        if len(rows) == 0:
            lines.append("(no rows)")

        return "\n".join(lines)

    def select_where(
        self,
        table_name: str,
        selected_cols: Optional[List[str]],
        where_col: str,
        where_val: str
    ) -> str:
        table = self.storage.load_table(table_name)
        if table is None:
            return f"❌ Table '{table_name}' does not exist."

        cols = table["columns"]
        rows = table["rows"]

        if where_col not in cols:
            return f"❌ Unknown column in WHERE: '{where_col}'."

        if selected_cols is None or selected_cols == ["*"]:
            selected_cols = cols
        else:
            selected_cols = self._normalize_columns(selected_cols)
            for col in selected_cols:
                if col not in cols:
                    return f"❌ Unknown column '{col}'."

        col_indices = [cols.index(c) for c in selected_cols]
        where_idx = cols.index(where_col)

        filtered_rows = [r for r in rows if str(r[where_idx]) == where_val]

        header = " | ".join(selected_cols)
        sep = "-" * len(header)
        lines = [header, sep]

        for row in filtered_rows:
            line = " | ".join(str(row[idx]) for idx in col_indices)
            lines.append(line)

        if len(filtered_rows) == 0:
            lines.append("(no matching rows)")

        return "\n".join(lines)

    # ---------- DESCRIBE, SHOW TABLES ----------

    def describe_table(self, table_name: str) -> str:
        table = self.storage.load_table(table_name)
        if table is None:
            return f"❌ Table '{table_name}' does not exist."
        cols = table["columns"]
        lines = [f"Table: {table_name}", "Columns:"]
        for idx, c in enumerate(cols):
            lines.append(f"  {idx+1}. {c}")
        return "\n".join(lines)

    def show_tables(self) -> str:
        tables = self.storage.list_tables()
        if not tables:
            return "No tables found."
        lines = ["Tables:"]
        for t in tables:
            lines.append(f" - {t}")
        return "\n".join(lines)