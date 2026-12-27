import tkinter as tk

def create_resolution_window(root):
    # root window title and dimension
    root.title("Resolution Tracker")
    # Set geometry (widthxheight)
    root.geometry('350x200')

def create_lables(root, date, week_number):
    date_lbl = tk.Label(root, text=f"Todays date: {date}")
    week_number_lbl = tk.Label(root, text=f"Week: {week_number}")

    date_lbl.grid(column=0, row=0, sticky="W")
    week_number_lbl.grid(column=0, row=1, sticky="W")

def create_check_boxes(root, social_initial, research_initial, on_toggle):
    # Initialize with the values currently stored in the database (0 or 1)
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

    # Return the vars so Python doesn't garbage collect them while mainloop runs
    return social_var, research_var

def create_resolution_window_buttons(root, on_press):
    books_btn = tk.Button(root, text = "open books page")
    books_btn.grid(column=0, row=3, sticky="W", command=lambda: on_press())