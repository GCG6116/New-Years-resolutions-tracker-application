import tkinter as tk

def create_gui():
    # create root window
    root = tk.Tk()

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
    lbl = tk.Label(root, text = "Are you a Geek?")
    lbl.grid()

    # function to display text when
    # button is clicked
    def clicked():
        lbl.configure(text = "I just got clicked")

    # button widget with red color text
    # inside
    btn = tk.Button(root, text = "Click me" ,
                fg = "red", command=clicked)
    # set Button grid
    btn.grid(column=1, row=0)