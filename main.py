
from engine import MiniDB


def clean_input(raw: str) -> str:
    raw = raw.strip()
    if raw.endswith(";"):
        raw = raw[:-1]
    return raw.strip()


def parse_columns_list(text: str):
    return [c.strip() for c in text.split(",") if c.strip()]


def parse_values_list(text: str):
    parts = text.split(",")
    cleaned = []
    for p in parts:
        p = p.strip()
        if p.startswith("'") and p.endswith("'"):
            p = p[1:-1]
        elif p.startswith('"') and p.endswith('"'):
            p = p[1:-1]
        cleaned.append(p)
    return cleaned


def handle_command(db: MiniDB, command: str) -> str:
    if not command:
        return ""

    upper = command.upper()

    if upper == "HELP":
        return __doc__ or ""

    if upper in ("EXIT", "QUIT"):
        return "EXIT"

    if upper.startswith("SHOW TABLES"):
        return db.show_tables()

    if upper.startswith("DESCRIBE "):
        parts = command.split()
        if len(parts) != 2:
            return "Usage: DESCRIBE table_name"
        table_name = parts[1]
        return db.describe_table(table_name)

    # CREATE TABLE
    if upper.startswith("CREATE TABLE"):
        try:
            before_paren, paren_part = command.split("(", 1)
            paren_content = paren_part.rsplit(")", 1)[0]
            cols = parse_columns_list(paren_content)

            tokens = before_paren.split()
            if len(tokens) < 3:
                return "Usage: CREATE TABLE table_name (col1, col2, ...)"
            table_name = tokens[2]
            return db.create_table(table_name, cols)
        except ValueError:
            return "❌ Invalid CREATE TABLE syntax."

    # INSERT INTO
    if upper.startswith("INSERT INTO"):
        try:
            before_values, values_part = command.split("VALUES", 1)
            before_values_tokens = before_values.split()
            if len(before_values_tokens) < 3:
                return "Usage: INSERT INTO table_name VALUES (v1, v2, ...)"

            table_name = before_values_tokens[2]

            values_part = values_part.strip()
            if "(" not in values_part or ")" not in values_part:
                return "❌ Invalid INSERT syntax. Missing parentheses."
            inside = values_part.split("(", 1)[1].rsplit(")", 1)[0]

            values = parse_values_list(inside)
            return db.insert_into(table_name, values)
        except ValueError:
            return "❌ Invalid INSERT syntax."

    # SELECT
    if upper.startswith("SELECT "):
        try:
            select_part = command[6:].strip()  # after SELECT
            if "FROM" not in select_part.upper():
                return "Usage: SELECT col1, col2 FROM table_name [WHERE col = value]"

            proj_part, from_part = select_part.split("FROM", 1)
            proj_cols = parse_columns_list(proj_part)

            from_part = from_part.strip()

            if "WHERE" not in from_part.upper():
                table_name = from_part.split()[0]
                return db.select_all(table_name, proj_cols)

            # With WHERE
            before_where, where_part = from_part.split("WHERE", 1)
            table_name = before_where.strip().split()[0]

            where_part = where_part.strip()
            if "=" not in where_part:
                return "Usage: ... WHERE column = value"

            col_name, col_value = where_part.split("=", 1)
            col_name = col_name.strip()
            col_value = col_value.strip()

            if col_value.startswith("'") and col_value.endswith("'"):
                col_value = col_value[1:-1]
            elif col_value.startswith('"') and col_value.endswith('"'):
                col_value = col_value[1:-1]

            return db.select_where(table_name, proj_cols, col_name, col_value)
        except Exception as e:
            return f"❌ Error parsing SELECT: {e}"

    return "❌ Unknown command. Type HELP to see supported commands."


def main():
    db = MiniDB()
    print("Mini DBMS Query Simulator")
    print("Type HELP to see supported commands. Type EXIT to quit.\n")

    while True:
        try:
            raw = input("MiniDB> ")
        except EOFError:
            break

        command = clean_input(raw)
        result = handle_command(db, command)

        if result == "EXIT":
            print("Goodbye!")
            break

        if result:
            print(result)


if __name__ == "__main__":
    main()