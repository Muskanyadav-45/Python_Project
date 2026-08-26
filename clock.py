import tkinter as tk
from time import strftime

root = tk.Tk()
root.title("Clock")

label = tk.Label(root, font=("Arial", 40))
label.pack()

def update():
    label.config(text=strftime("%H:%M:%S"))
    root.after(1000, update)

update()
root.mainloop()
