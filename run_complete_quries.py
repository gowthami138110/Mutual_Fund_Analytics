import sqlite3
from pathlib import Path

db_path = Path("bluestock_mf_complete.db")
sql_path = Path("sql/quries_complete.sql")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

with open(sql_path, "r", encoding="utf-8") as file:
    sql_script = file.read()

queries = [
    query.strip()
    for query in sql_script.split(";")
    if query.strip()
]

for i, query in enumerate(queries, start=1):
    print(f"\nQUERY {i}")
    print("-" * 50)

    cursor.execute(query)
    rows = cursor.fetchall()

    for row in rows:
        print(row)

conn.close()

print("\nAll queries executed.")