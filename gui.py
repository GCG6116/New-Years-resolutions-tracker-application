import tkinter as tk
from tkinter import ttk

def create_resolution_window(root):
    root.title("Resolution Tracker")
    root.geometry("320x230")
    root.resizable(False, False)

    # Set a clean default style using native OS widgets
    style = ttk.Style(root)
    style.configure("Header.TLabel", font=("Segoe UI", 12, "bold"))
    style.configure("Subheader.TLabel", font=("Segoe UI", 10))
    style.configure("TCheckbutton", font=("Segoe UI", 10))
    style.configure("TButton", font=("Segoe UI", 10))

    # Give the whole root window breathing room around the edges
    root.configure(padx=20, pady=20)

def create_lables(root, date, week_number):
    date_lbl = ttk.Label(root, text=f"Today's date: {date}", style="Header.TLabel")
    week_number_lbl = ttk.Label(root, text=f"Week {week_number}", style="Subheader.TLabel")

    date_lbl.grid(column=0, row=0, sticky="W", pady=(0, 2))
    week_number_lbl.grid(column=0, row=1, sticky="W", pady=(0, 12))

def create_check_boxes(root, social_initial, research_initial, on_toggle):
    social_var = tk.IntVar(value=social_initial)
    research_var = tk.IntVar(value=research_initial)

    social_checkbox = ttk.Checkbutton(
        root,
        text="Social",
        variable=social_var,
        command=lambda: on_toggle("social_res", social_var.get())
    )
    social_checkbox.grid(column=0, row=2, sticky="W", pady=4)

    research_checkbox = ttk.Checkbutton(
        root,
        text="Research",
        variable=research_var,
        command=lambda: on_toggle("research_res", research_var.get())
    )
    research_checkbox.grid(column=0, row=3, sticky="W", pady=4)

    return social_var, research_var

def create_resolution_window_buttons(root, on_press):
    books_btn = ttk.Button(root, text="Open Books Page", command=on_press)
    books_btn.grid(column=0, row=4, sticky="W", pady=(16, 0), ipadx=6, ipady=2)

def create_start_book_window(root, on_submit):
    win = tk.Toplevel(root)
    win.title("Start a New Book")
    win.geometry("320x160")
    win.resizable(False, False)

    frame = ttk.Frame(win, padding=20)
    frame.pack(fill="both", expand=True)

    ttk.Label(frame, text="Enter a new book title:", style="Header.TLabel").pack(anchor="w", pady=(0, 8))

    title_entry = ttk.Entry(frame, font=("Segoe UI", 10))
    title_entry.pack(fill="x", pady=(0, 12))
    title_entry.focus()

    def submit():
        title = title_entry.get().strip()
        if title:
            on_submit(title)
            win.destroy()

    # Let the user press Enter to submit too
    title_entry.bind("<Return>", lambda event: submit())

    submit_btn = ttk.Button(frame, text="Start Book", command=submit)
    submit_btn.pack(anchor="e", ipadx=6, ipady=2)

def create_end_book_window(root, book_title, on_finish):
    win = tk.Toplevel(root)
    win.title("Current Book")
    win.geometry("320x160")
    win.resizable(False, False)

    frame = ttk.Frame(win, padding=20)
    frame.pack(fill="both", expand=True)

    ttk.Label(frame, text="Currently reading:", style="Subheader.TLabel").pack(anchor="w")
    ttk.Label(frame, text=book_title, style="Header.TLabel", wraplength=280).pack(anchor="w", pady=(2, 16))

    def finish():
        on_finish(book_title)
        win.destroy()

    finish_btn = ttk.Button(frame, text="Have you finished this book?", command=finish)
    finish_btn.pack(anchor="e", ipadx=6, ipady=2)