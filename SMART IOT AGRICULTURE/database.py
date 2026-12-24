"""SQLite storage for the Smart Agriculture ESP32 project.

Run this module with regular desktop Python (CPython), not the ESP32
MicroPython interpreter. The SQLite file is created beside this script.
"""

from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).resolve().with_name("smart_agriculture.db")

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS measurement_cycles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    recorded_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
    dht1_temperature_c REAL,
    dht1_humidity_pct REAL,
    dht2_temperature_c REAL,
    dht2_humidity_pct REAL,
    dht3_temperature_c REAL,
    dht3_humidity_pct REAL,
    soil_gpio34_raw INTEGER,
    soil_gpio35_raw INTEGER,
    soil_gpio32_raw INTEGER
)
"""

INSERT_SQL = """
INSERT INTO measurement_cycles (
    dht1_temperature_c,
    dht1_humidity_pct,
    dht2_temperature_c,
    dht2_humidity_pct,
    dht3_temperature_c,
    dht3_humidity_pct,
    soil_gpio34_raw,
    soil_gpio35_raw,
    soil_gpio32_raw
) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
"""


def initialize_database():
    """Create the database and measurement table if they do not exist."""
    connection = sqlite3.connect(DB_PATH)
    try:
        connection.execute(CREATE_TABLE_SQL)
        connection.commit()
    finally:
        connection.close()
    return DB_PATH


def save_reading_cycle(readings):
    """Save one complete sampling cycle, allowing None for a failed sensor.

    Expected dictionary keys:
      dht1_temperature_c, dht1_humidity_pct,
      dht2_temperature_c, dht2_humidity_pct,
      dht3_temperature_c, dht3_humidity_pct,
      soil_gpio34_raw, soil_gpio35_raw, soil_gpio32_raw
    """
    values = (
        readings.get("dht1_temperature_c"),
        readings.get("dht1_humidity_pct"),
        readings.get("dht2_temperature_c"),
        readings.get("dht2_humidity_pct"),
        readings.get("dht3_temperature_c"),
        readings.get("dht3_humidity_pct"),
        readings.get("soil_gpio34_raw"),
        readings.get("soil_gpio35_raw"),
        readings.get("soil_gpio32_raw"),
    )

    connection = sqlite3.connect(DB_PATH)
    try:
        cursor = connection.execute(INSERT_SQL, values)
        connection.commit()
        return cursor.lastrowid
    finally:
        connection.close()


if __name__ == "__main__":
    database_file = initialize_database()
    print("Database is ready:")
    print(database_file)
    print("Table created: measurement_cycles")
    print("No sample readings were added.")
