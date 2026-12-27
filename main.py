import tkinter as tk
from datetime import datetime
import database_functions
import  gui

def main():
    DATABASE_NAME = "resolutions.db"

    # create tkinter root window
    root = tk.Tk()
    
    connection, cursor = database_functions.database_setup(DATABASE_NAME)
    if connection is None or cursor is None:
        return

    list_of_weeks = database_functions.return_list_of_rows(cursor, connection)
    todays_date = datetime.now()
    todays_date = datetime(2027, 1, 4)

    create_gui(root, todays_date, list_of_weeks)

    # Close the database cleanly when the window closes
    cursor.close()
    connection.close()
    print("Database connection closed")

def create_gui(root, todays_date, list_of_weeks):
    gui.create_window(root)

    todays_date_iso_format =  todays_date.strftime('%Y-%m-%d')
    print(todays_date_iso_format)

    week_number = find_week_number(list_of_weeks, todays_date)

    gui.create_lables(root, todays_date_iso_format, week_number)

    gui.create_check_boxes(root)

    # Execute Tkinter
    root.mainloop()

def find_week_number(list_of_weeks, todays_date):
    week_number_count = 0
    for row in list_of_weeks:
        week_start_date = datetime.fromisoformat(row[0])

        if todays_date >= week_start_date:
            week_number_count += 1
        elif (week_number_count != 0):
            return week_number_count
        else:
            return "Not started yet"

if __name__ == '__main__':
    main()