from itertools import cycle
from PIL import Image,ImageTk
import time
import tkinter as tk

root=tk.Tk()
root.title("Image Slideshow")

#list of image path
image_paths=[
    r"C:\Users\singh\OneDrive\Documents\mumpap.jpg",
    r"C:\Users\singh\OneDrive\Documents\krishna.jpg",
    r"C:\Users\singh\OneDrive\Documents\banto.jpg",
    r"C:\Users\singh\OneDrive\Documents\krishnaa.jpg",
    r"C:\Users\singh\OneDrive\Documents\mumma.jpg"
]

#resize the images 
image_size=(1080,1080)
images=[Image.open(path).resize(image_size) for path in image_paths]
photo_images=[ImageTk.PhotoImage(image) for image in images ]

label=tk.Label(root)
label.pack()

def update_image():
    for photo_image in photo_images:
        label.config(image=photo_image)
        label.update()
        time.sleep(3)

slideshow=cycle(photo_images)

def start_slideshow():
    for _ in range(len(image_paths)):
        update_image()

play_button=tk.Button(root,text="Play slideshow",command=start_slideshow)
play_button.pack()

root.mainloop()