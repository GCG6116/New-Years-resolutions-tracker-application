import tkinter as tk
from database_creation import database_setup
from  GUI_creation import create_gui

def main():
    # setup for sqlite3 in python
    connection = None
    cursor = None
    DATABASE_NAME = "resolutions.db"

    # create tkinter root window
    root = tk.Tk()

    database_setup(connection, cursor, DATABASE_NAME)
    create_gui(root)

if __name__ == '__main__':
    main()