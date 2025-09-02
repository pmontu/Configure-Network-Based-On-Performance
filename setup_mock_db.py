import sqlite3

# Connect to SQLite database (creates file if it doesn't exist)
conn = sqlite3.connect('network_performance.db')
cursor = conn.cursor()

# Create a single table for network performance
cursor.execute('''
CREATE TABLE IF NOT EXISTS network_performance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    latency REAL,
    bandwidth REAL,
    packet_loss REAL
)
''')

# Insert 10 mock data rows
mock_data = [
    ('2025-09-02 10:00:00', 20.5, 100.2, 0.1),
    ('2025-09-02 10:05:00', 22.1, 98.7, 0.3),
    ('2025-09-02 10:10:00', 19.8, 102.3, 0.0),
    ('2025-09-02 10:15:00', 21.0, 101.5, 0.2),
    ('2025-09-02 10:20:00', 18.7, 99.9, 0.1),
    ('2025-09-02 10:25:00', 23.2, 97.8, 0.4),
    ('2025-09-02 10:30:00', 20.0, 100.0, 0.0),
    ('2025-09-02 10:35:00', 19.5, 103.1, 0.2),
    ('2025-09-02 10:40:00', 21.8, 98.3, 0.3),
    ('2025-09-02 10:45:00', 22.5, 101.0, 0.1)
]
cursor.executemany('INSERT INTO network_performance (timestamp, latency, bandwidth, packet_loss) VALUES (?, ?, ?, ?)', mock_data)

conn.commit()
conn.close()
