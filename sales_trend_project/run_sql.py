import sqlite3

conn = sqlite3.connect("sales.db")
cursor = conn.cursor()

with open("create_table.sql", "r") as f:
    cursor.executescript(f.read())
with open("insert_data.sql", "r") as f:
    cursor.executescript(f.read())
print("\n--- MONTHLY SALES TREND ---")
with open("trend_analysis.sql", "r") as f:
    query = f.read()
    for row in cursor.execute(query):
        print(row)

conn.commit()
conn.close()
