import tkinter as tk

win = tk.Tk()
win.title("Taille min & max")

# Taille minimale de la fenêtre
win.minsize(300, 150)

# Taille maximale de la fenêtre
win.maxsize(400, 200)

lbl_mini = tk.Label(win, text="Minimum = 300 x 150")
lbl_mini.pack(padx=50, pady=10)
lbl_maxi = tk.Label(win, text="Maximum = 400 x 200")
lbl_maxi.pack(padx=50, pady=10)

win.mainloop()
