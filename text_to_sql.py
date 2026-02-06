#!/usr/bin/env python3
"""
Text-to-SQL Converter
Convert natural language queries to SQL statements instantly.
"""

import re
import json
from pathlib import Path


class TextToSQL:
    """Convert natural language to SQL queries."""

    def __init__(self):
        self.tables = {}
        self.queries = []

    def add_table(self, table_name: str, columns: dict):
        """Define a table schema."""
        self.tables[table_name] = columns

    def generate_select(self, table: str, conditions: dict = None,
                        limit: int = None, order_by: str = None,
                        order_dir: str = "ASC") -> str:
        """Generate SELECT query from natural language components."""
        cols = ", ".join(self.tables.get(table, {}).keys())
        query = f"SELECT {cols} FROM {table}"

        if conditions:
            where = " AND ".join(f"{k} = '{v}'" for k, v in conditions.items())
            query += f" WHERE {where}"

        if order_by:
            query += f" ORDER BY {order_by} {order_dir}"

        if limit:
            query += f" LIMIT {limit}"

        self.queries.append(query)
        return query

    def generate_insert(self, table: str, values: dict) -> str:
        """Generate INSERT query."""
        cols = ", ".join(values.keys())
        vals = ", ".join(f"'{v}'" for v in values.values())
        query = f"INSERT INTO {table} ({cols}) VALUES ({vals})"
        self.queries.append(query)
        return query

    def generate_update(self, table: str, values: dict, where: dict) -> str:
        """Generate UPDATE query."""
        set_clause = ", ".join(f"{k} = '{v}'" for k, v in values.items())
        where_clause = " AND ".join(f"{k} = '{v}'" for k, v in where.items())
        query = f"UPDATE {table} SET {set_clause} WHERE {where_clause}"
        self.queries.append(query)
        return query

    def generate_delete(self, table: str, where: dict) -> str:
        """Generate DELETE query."""
        where_clause = " AND ".join(f"{k} = '{v}'" for k, v in where.items())
        query = f"DELETE FROM {table} WHERE {where_clause}"
        self.queries.append(query)
        return query

    def natural_to_sql(self, text: str) -> str:
        """Convert natural language to SQL (basic pattern matching)."""
        text = text.lower()

        # SELECT patterns
        if "get all" in text or "show all" in text or "list" in text:
            if "from" in text:
                for table in self.tables:
                    if table in text:
                        return self.generate_select(table)

        if "how many" in text or "count" in text:
            if "from" in text:
                for table in self.tables:
                    if table in text:
                        return f"SELECT COUNT(*) FROM {table}"

        if "where" in text:
            for table in self.tables:
                if table in text:
                    conditions = {}
                    for col in self.tables[table]:
                        if col in text:
                            # Extract value after common patterns
                            match = re.search(f'{col}\\s*[=:]\\s*(\\w+)', text)
                            if match:
                                conditions[col] = match.group(1)
                    return self.generate_select(table, conditions)

        return "-- Could not parse: " + text


def demo():
    """Demo the Text-to-SQL converter."""
    converter = TextToSQL()

    # Define a sample schema
    converter.add_table("users", {
        "id": "INTEGER PRIMARY KEY",
        "name": "TEXT",
        "email": "TEXT",
        "created_at": "DATETIME"
    })

    converter.add_table("orders", {
        "id": "INTEGER PRIMARY KEY",
        "user_id": "INTEGER",
        "total": "DECIMAL",
        "status": "TEXT"
    })

    print("Text-to-SQL Converter Demo")
    print("=" * 40)

    # Generate various queries
    queries = [
        ("Show all users", converter.generate_select("users")),
        ("Count orders", "SELECT COUNT(*) FROM orders"),
        ("Get user where id = 1", converter.generate_select("users", {"id": "1"})),
        ("Insert new user", converter.generate_insert("users", {
            "name": "John Doe",
            "email": "john@example.com",
            "created_at": "2024-01-01"
        })),
        ("Natural: find users where email = test", converter.natural_to_sql(
            "find users where email = test"))
    ]

    for desc, sql in queries:
        print(f"\nInput: {desc}")
        print(f"SQL: {sql}")

    print("\n" + "=" * 40)
    print("All queries generated successfully!")


if __name__ == "__main__":
    demo()
