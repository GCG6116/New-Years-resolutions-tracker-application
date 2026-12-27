import sqlite3
import datetime
import tkinter

def main():

    # setup for sqlite3 in python
    connection = None
    cursor = None
    DATABASE_NAME = "resolutions.db"

    try:
        
        connection = sqlite3.connect(DATABASE_NAME)
        print("Database connected successfully")

        cursor = connection.cursor()
        # for testing creation
        #delete_resolutions_table(cursor, connection)
        #setup_resolutions_table(cursor, connection)

        # for testing tkinter
        gui_creation()

    except sqlite3.Error as error:
        print("Database error:", error)

    finally:

        if cursor is not None:
            cursor.close()


        if connection is not None:
            connection.close()
            print("Database connection closed")

def gui_creation():
    # create root window
    root = tkinter.Tk()

    create_window(root)

    creates_button(root)

    # Execute Tkinter
    root.mainloop()

def create_window(root):
    # root window title and dimension
    root.title("Welcome to GeekForGeeks")
    # Set geometry (widthxheight)
    root.geometry('350x200')

def creates_button(root):
    # adding a label to the root window
    lbl = tkinter.Label(root, text = "Are you a Geek?")
    lbl.grid()

    # function to display text when
    # button is clicked
    def clicked():
        lbl.configure(text = "I just got clicked")

    # button widget with red color text
    # inside
    btn = tkinter.Button(root, text = "Click me" ,
                fg = "red", command=clicked)
    # set Button grid
    btn.grid(column=1, row=0)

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