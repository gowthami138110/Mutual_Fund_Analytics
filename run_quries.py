import sqlite3
from pathlib import Path

BASE = Path(__file__).resolve().parent

conn = sqlite3.connect(BASE / "bluestock_mf.db")

sql_file = BASE / "sql" / "quries.sql"

with open(sql_file, "r", encoding="utf-8") as file:
    sql = file.read()

queries = [q.strip() for q in sql.split(";") if q.strip()]

for i, query in enumerate(queries, start=1):
    print(f"\n========== QUERY {i} ==========")

    try:
        cursor = conn.execute(query)
        rows = cursor.fetchall()

        print([column[0] for column in cursor.description])

        for row in rows[:10]:
            print(row)

        print("Rows returned:", len(rows))

    except Exception as error:
        print("Error:", error)

conn.close()