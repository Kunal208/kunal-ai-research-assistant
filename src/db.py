import sqlite3

DATABASE_NAME = "assistant.db"


def create_table():
    # Connect to the database (creates it if it does not exist)
    connection = sqlite3.connect(DATABASE_NAME)

    # Allows us to execute SQL commands
    cursor = connection.cursor()

    # Create the qa_log table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS qa_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT NOT NULL,
        answer TEXT NOT NULL,
        source TEXT,
        timestamp TEXT NOT NULL
    )
    """)

    # Save changes
    connection.commit()

    # Close connection
    connection.close()




def log_qa(question, answer, source, timestamp):
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO qa_log (question, answer, source, timestamp)
        VALUES (?, ?, ?, ?)
    """, (question, answer, source, timestamp))

    connection.commit()
    connection.close()

def get_history():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM qa_log
        ORDER BY id DESC
        LIMIT 10
    """)

    rows = cursor.fetchall()

    connection.close()

    return rows