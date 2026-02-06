# Text-to-SQL Converter

**Commercial license available [on Gumroad →](GUMROAD_LINK_HERE)**

Convert natural language queries to SQL statements instantly. Perfect for developers, analysts, and anyone working with databases.

## Features

- **Natural Language → SQL**: Convert plain English to SQL queries
- **Schema Definition**: Define your table schemas easily
- **Query Generation**: Support for SELECT, INSERT, UPDATE, DELETE
- **Python Library**: Import and use in your own projects
- **CLI Demo**: Run standalone to test and learn

## Installation

```bash
git clone https://github.com/aiden-backstack/text-to-sql.git
cd text-to-sql
pip install -r requirements.txt
```

## Usage

### As a Python Library

```python
from text_to_sql import TextToSQL

converter = TextToSQL()

# Define your schema
converter.add_table("users", {
    "id": "INTEGER PRIMARY KEY",
    "name": "TEXT", 
    "email": "TEXT"
})

# Generate queries
sql = converter.generate_select("users")
# Output: SELECT id, name, email FROM users

# Natural language conversion
sql = converter.natural_to_sql("find users where email = test")
# Output: SELECT id, name, email FROM users WHERE email = 'test'
```

### CLI Demo

```bash
python3 text_to_sql.py
```

## Requirements

- Python 3.7+
- No external dependencies

## Use Cases

- Rapid prototyping
- Query building for non-SQL users
- Learning SQL syntax
- Automated report generation

## License

MIT License - See LICENSE file for details.

## Support

For issues or custom features, contact @aidencole
