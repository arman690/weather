import sqlite3

conn = sqlite3.connect("weather_data.db")
cur = conn.cursor()

cur.execute("""
    SELECT date, max_temp_c FROM weather WHERE max_temp_c > 25
""")

rows = cur.fetchall()
for row in rows:
    print(row)

conn.close()