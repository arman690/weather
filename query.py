import sqlite3

THRESHOLD = 25
conn = sqlite3.connect("weather_data.db")
cur = conn.cursor()
# query for days with max temperature over threshold
cur.execute("""
    SELECT date, max_temp_c FROM weather WHERE max_temp_c > ?
""", (THRESHOLD,))

rows = cur.fetchall()
print(f"Days above {THRESHOLD}°C:")      # outside the loop: printed once
for date, temp in rows:
    print(f"  {date}: {temp}°C")         # inside the loop: printed per row
# average max temperature
cur.execute("""
    SELECT AVG(max_temp_c) FROM weather;""")
avg_temp = cur.fetchone()[0]
print(f"Average max temperature: {avg_temp:.2f} °C")

# top 5 hottest days
cur.execute("""
    SELECT date, max_temp_c FROM weather ORDER BY max_temp_c DESC LIMIT 5
""")
top_5_rows = cur.fetchall()
print("Top 5 hottest days:")
for date, temp in top_5_rows:
    print(f"  {date}: {temp}°C")

# count of days with max temperature over threshold
cur.execute(""" SELECT COUNT(*) FROM weather WHERE max_temp_c > ? """, (THRESHOLD,))
count = cur.fetchone()[0]
print(f"Number of days with max temperature over {THRESHOLD}°C: {count}")    

conn.close()