import tkinter as tk

root = tk.Tk()
root.title("Test Window")
root.geometry("300x200")

label = tk.Label(root, text="अगर ये दिखे तो Tkinter ठीक है")
label.pack()

root.mainloop()
