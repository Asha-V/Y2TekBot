
import sqlite3

database_path = "data/database/y2tekbot.db"
sql_file_path = "sql/bitcoin_analytics.sql"

# Connect to SQLite database
connection = sqlite3.connect(database_path)

# Read SQL queries from file
with open(sql_file_path, "r") as file:
    sql_script = file.read()

# Execute each SQL query separately
cursor = connection.cursor()

queries = [
    query.strip()
    for query in sql_script.split(";")
    if query.strip()
]

for index, query in enumerate(queries, start=1):
    print(f"\n========== SQL QUERY {index} ==========")
    print(query)

    cursor.execute(query)

    if cursor.description:
        columns = [description[0] for description in cursor.description]
        print("\nColumns:", columns)

        for row in cursor.fetchall():
            print(row)

connection.close()

print("\nAll SQL analytics queries executed successfully!")
