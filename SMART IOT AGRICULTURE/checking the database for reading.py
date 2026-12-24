import sqlite3

db_path = r"C:\Users\shiku\Documents\Codex\2026-11-23\duee\smart_agriculture.db"

with sqlite3.connect(db_path) as connection:
    rows = connection.execute("""
        SELECT id, recorded_at,
               dht1_temperature_c, dht1_humidity_pct,
               soil_gpio34_raw
        FROM measurement_cycles
        ORDER BY id DESC
    """).fetchall()

if not rows:
    print("No readings saved yet.")
else:
    print("ID | Recorded at | Temperature C | Humidity % | Soil raw")
    for row in rows:
        print(row)