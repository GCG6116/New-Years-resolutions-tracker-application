import tkinter as tk

def create_window(root):
    # root window title and dimension
    root.title("Resolution Tracker")
    # Set geometry (widthxheight)
    root.geometry('350x200')

def create_lables(root, date, week_number):
    date_lbl = tk.Label(root, text=f"Todays date: {date}")
    week_number_lbl = tk.Label(root, text=f"Week: {week_number}")

    date_lbl.grid(column=0, row=0, sticky="W")
    week_number_lbl.grid(column=0, row=1, sticky="W")

def create_check_boxes(root):
    social_var = tk.IntVar()
    social_checkbox = tk.Checkbutton(root, text="social", variable=social_var)
    social_checkbox.grid(column=0, row=2, sticky="W")

    #research_var = tk.IntVar()
    research_checkbox = tk.Checkbutton(root, text="research")
    research_checkbox.grid(column=0, row=3, sticky="W")

def creates_tkinter_widgets(root):
    # an example from website
    # adding a label to the root window
    lbl = tk.Label(root, text = "Are you a Geek?")
    lbl.grid()

    # function to display text when
    # button is clicked
    def clicked():
        lbl.configure(text = "I just got clicked")

    # button widget with red color text
    # inside
    btn = tk.Button(root, text = "Click me" , fg = "red", command=clicked)
    # set Button grid
    btn.grid()

