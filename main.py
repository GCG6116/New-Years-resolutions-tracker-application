import tkinter as tk
from datetime import datetime
import database_functions as dbf
import gui

def main():
    DATABASE_NAME = "resolutions.db"
    root = tk.Tk()
    
    connection, cursor = dbf.database_setup(DATABASE_NAME)
    if connection is None or cursor is None:
        return

    list_of_weeks = dbf.return_resolutions_list(cursor, connection)
    todays_date = datetime(2027, 1, 4)

    create_gui(root, todays_date, list_of_weeks, cursor, connection)

    cursor.close()
    connection.close()
    print("Database connection closed")

def create_gui(root, todays_date, list_of_weeks, cursor, connection):
    gui.create_resolution_window(root)

    todays_date_iso_format = todays_date.strftime('%Y-%m-%d')
    week_number = find_week_number(list_of_weeks, todays_date)

    gui.create_lables(root, todays_date_iso_format, week_number)

    if isinstance(week_number, int):
        current_week_row = list_of_weeks[week_number - 1]
        start_of_week = current_week_row[0]
        social_val = current_week_row[1]
        research_val = current_week_row[2]

        def handle_checkbox_toggle(column_name, new_value):
            dbf.update_resolution(
                cursor, connection, start_of_week, column_name, new_value
            )
            print(f"Updated {start_of_week}: {column_name} -> {new_value}")

        checkbox_vars = gui.create_check_boxes(
            root, social_val, research_val, handle_checkbox_toggle
        )

    def handle_start_book(title):
        dbf.add_book(cursor, connection, title, todays_date_iso_format)
        print(f"Started book: {title} on {todays_date_iso_format}")

    def handle_finish_book(title):
        dbf.finish_book(cursor, connection, title, todays_date_iso_format)
        print(f"Finished book: {title} on {todays_date_iso_format}")

    def handle_books_btn_press():
        list_of_books = dbf.return_books_list(cursor, connection)
        ongoing_book_title = None

        for book in list_of_books:
            if book[2] is None:
                ongoing_book_title = book[0]
                break

        if ongoing_book_title is not None:
            gui.create_end_book_window(root, ongoing_book_title, handle_finish_book)
        else:
            gui.create_start_book_window(root, handle_start_book)

    # Actually draw the button on the main window and wire it up
    gui.create_resolution_window_buttons(root, handle_books_btn_press)

    root.mainloop()

def find_week_number(list_of_weeks, todays_date):
    week_number_count = 0
    for row in list_of_weeks:
        week_start_date = datetime.fromisoformat(row[0])

        if todays_date >= week_start_date:
            week_number_count += 1
        elif week_number_count != 0:
            return week_number_count
        else:
            return "Not started yet"
    return week_number_count

if __name__ == '__main__':
    main()