import tkinter as tk

def create_resolution_window(root):
    root.title("Resolution Tracker")
    root.geometry('350x200')

def create_lables(root, date, week_number):
    date_lbl = tk.Label(root, text=f"Todays date: {date}")
    week_number_lbl = tk.Label(root, text=f"Week: {week_number}")

    date_lbl.grid(column=0, row=0, sticky="W")
    week_number_lbl.grid(column=0, row=1, sticky="W")

def create_check_boxes(root, social_initial, research_initial, on_toggle):
    social_var = tk.IntVar(value=social_initial)
    research_var = tk.IntVar(value=research_initial)

    social_checkbox = tk.Checkbutton(
        root, 
        text="social", 
        variable=social_var,
        command=lambda: on_toggle("social_res", social_var.get())
    )
    social_checkbox.grid(column=0, row=2, sticky="W")

    research_checkbox = tk.Checkbutton(
        root, 
        text="research", 
        variable=research_var,
        command=lambda: on_toggle("research_res", research_var.get())
    )
    research_checkbox.grid(column=0, row=3, sticky="W")

    return social_var, research_var

def create_resolution_window_buttons(root, on_press):
    books_btn = tk.Button(root, text="Open books page", command=on_press)
    books_btn.grid(column=0, row=4, sticky="W", pady=(10, 0))

def create_start_book_window(root, on_submit):
    win = tk.Toplevel(root)
    win.title("Start a New Book")
    win.geometry("300x150")

    tk.Label(win, text="Enter a new book title:").pack(pady=(15, 5))

    title_entry = tk.Entry(win, width=30)
    title_entry.pack(pady=5)
    title_entry.focus()

    def submit():
        title = title_entry.get().strip()
        if title:
            on_submit(title)
            win.destroy()

    submit_btn = tk.Button(win, text="Start Book", command=submit)
    submit_btn.pack(pady=10)

def create_end_book_window(root, book_title, on_finish):
    win = tk.Toplevel(root)
    win.title("Current Book")
    win.geometry("300x150")

    tk.Label(win, text=f"Currently reading:\n{book_title}").pack(pady=(15, 10))

    def finish():
        on_finish(book_title)
        win.destroy()

    finish_btn = tk.Button(win, text="Have you finished this book?", command=finish)
    finish_btn.pack(pady=5)