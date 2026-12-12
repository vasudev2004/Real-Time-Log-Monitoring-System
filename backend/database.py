import sqlite3

DATABASE = "logs/logs.db"


def initialize_db():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            level TEXT,
            message TEXT,
            UNIQUE(timestamp, level, message)
        )
    """)

    connection.commit()
    connection.close()


def insert_log(timestamp, level, message):

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO logs (timestamp, level, message)
        VALUES (?, ?, ?)
    """, (timestamp, level, message))

    connection.commit()
    connection.close()


def get_logs():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM logs ORDER BY id DESC")

    records = cursor.fetchall()

    connection.close()

    return records


if __name__ == "__main__":

    initialize_db()

    records = get_logs()

    print("\nStored Logs:\n")

    for record in records:
        print(record)