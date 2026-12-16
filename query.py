import sqlite3

conn = sqlite3.connect("weather_data.db")
cur = conn.cursor()

cur.execute("""
    SELECT date, max_temp_c FROM weather WHERE max_temp_c > 25
""")

rows = cur.fetchall()
for row in rows:
    print(row)

cur.execute("""
    SELECT AVG(max_temp_c) FROM weather;""")
avg_temp = cur.fetchone()[0]
print(f"Average max temperature: {avg_temp:.2f} °C")
cur.execute("""
    SELECT date, max_temp_c FROM weather ORDER BY max_temp_c DESC LIMIT 5
""")
top_5_rows = cur.fetchall()
print("Top 5 hottest days:")
for row in top_5_rows:
    print(row) 
cur.execute(""" SELECT COUNT(*) FROM weather WHERE max_temp_c > 25 """)
count = cur.fetchone()[0]
print(f"Number of days with max temperature over 25°C: {count}")    

conn.close()