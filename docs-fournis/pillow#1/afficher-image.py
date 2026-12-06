import tkinter as tk
from PIL import Image, ImageTk

# Ouverture de la photo
photo = Image.open("xiserge-koala-7830706_640.jpg")

win = tk.Tk()
win.title("Ma photo")

# Référence de la photo à afficher
win.image = ImageTk.PhotoImage(photo)

label = tk.Label(win, image=win.image)
label.pack()

win.mainloop()