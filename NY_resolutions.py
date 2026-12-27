import sqlite3
import datetime
import tkinter

def main():
    # create root window
    root = tkinter.Tk()

    # root window title and dimension
    root.title("Welcome to GeekForGeeks")
    # Set geometry (widthxheight)
    root.geometry('350x200')

    # all widgets will be here
    # Execute Tkinter
    root.mainloop()

    connection = None
    cursor = None
    DATABASE_NAME = "resolutions.db"

    try:
        
        connection = sqlite3.connect(DATABASE_NAME)
        print("Database connected successfully")

        cursor = connection.cursor()
        # for testing creation
        delete_resolutions_table(cursor, connection)

        setup_resolutions_table(cursor, connection)

    except sqlite3.Error as error:
        print("Database error:", error)

    finally:

        if cursor is not None:
            cursor.close()


        if connection is not None:
            connection.close()
            print("Database connection closed")

def create_table(cursor, connection):
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resolutions (
        start_of_week DATE PRIMARY KEY,
        social_res INTEGER NOT NULL,
        research_res INTEGER NOT NULL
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

def delete_resolutions_table(cursor, connection):
    cursor.execute("DROP TABLE IF EXISTS resolutions")
    connection.commit()


if __name__ == '__main__':
    main()