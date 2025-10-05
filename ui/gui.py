import tkinter as tk
from core import events

def run_gui():
    root = tk.Tk()
    root.title("Calendar App")

    tk.Label(root, text="Title").pack()
    title_entry = tk.Entry(root)
    title_entry.pack()

    tk.Label(root, text="Date (YYYY-MM-DD)").pack()
    date_entry = tk.Entry(root)
    date_entry.pack()

    tk.Label(root, text="Time (HH:MM)").pack()
    time_entry = tk.Entry(root)
    time_entry.pack()

    def add_event():
        events.add(title_entry.get(), date_entry.get(), time_entry.get())
        tk.Label(root, text="Event Added!").pack()

    tk.Button(root, text="Add Event", command=add_event).pack()
    root.mainloop()
