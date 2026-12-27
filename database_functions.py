import sqlite3
import datetime

def database_setup(NAME):
    try:
        connection = sqlite3.connect(NAME)
        print("Database connected successfully")
        cursor = connection.cursor()

        # Run this once after deleting the old resolutions.db
        #delete_tables(cursor, connection)
        #setup_resolutions_table(cursor, connection)

        return connection, cursor

    except sqlite3.Error as error:
        print("Database error:", error)
        return None, None

def create_table(cursor, connection):
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resolutions (
        start_of_week DATE PRIMARY KEY,
        social_res INTEGER NOT NULL,
        research_res INTEGER NOT NULL
    )
""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        Title STRING PRIMARY KEY,
        start_date DATE NOT NULL,
        end_date DATE 
    )
""")
    connection.commit()

def fill_table(cursor, connection):
    start_date = datetime.date(2027, 1, 4)
    end_date = datetime.date(2028, 1, 1)
    date = start_date

    while date < end_date:
        cursor.execute(
            "INSERT INTO resolutions VALUES (?, ?, ?)",
            (date.isoformat(), 0, 0)
        )
        date += datetime.timedelta(days=7)

    connection.commit()

def setup_resolutions_table(cursor, connection):
    create_table(cursor, connection)
    fill_table(cursor, connection)

def delete_tables(cursor, connection):
    cursor.execute("DROP TABLE IF EXISTS resolutions")
    cursor.execute("DROP TABLE IF EXISTS books")
    connection.commit()

def return_resolutions_list(cursor, connection):
    cursor.execute("SELECT * FROM resolutions")
    connection.commit()
    return cursor.fetchall()

def update_resolution(cursor, connection, start_of_week, column_name, value):
    if column_name not in ("social_res", "research_res"):
        raise ValueError("Invalid column name")

    query = f"UPDATE resolutions SET {column_name} = ? WHERE start_of_week = ?"
    cursor.execute(query, (value, start_of_week))
    connection.commit()

def return_books_list(cursor, connection):
    cursor.execute("SELECT * FROM books")
    return cursor.fetchall()

def add_book(cursor, connection, title, start_date):
    cursor.execute(
        "INSERT INTO books (Title, start_date, end_date) VALUES (?, ?, ?)",
        (title, start_date, None)
    )
    connection.commit()

def finish_book(cursor, connection, title, end_date):
    cursor.execute(
        "UPDATE books SET end_date = ? WHERE Title = ?",
        (end_date, title)
    )
    connection.commit()