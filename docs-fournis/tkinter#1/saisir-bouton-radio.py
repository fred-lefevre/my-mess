import tkinter as tk
from tkinter import ttk

def cmd_reponse():
    # Récupération du choix
    val = reponse.get()
    print(f"Choix : {val}")
    
win = tk.Tk()
win.title("Boutons radio")
win.minsize(250, 50)

lbl_message = tk.Label(win, text="Votre choix")
lbl_message.pack(side=tk.LEFT, padx=20)

# Variable contenant la reponse
reponse = tk.StringVar()

# Premier bouton radio
reponse_un = ttk.Radiobutton(win, text="Un", variable=reponse, value="UN", command = cmd_reponse)
reponse_un.pack(side=tk.LEFT, padx=5)

# Second bouton radio
reponse_deux = ttk.Radiobutton(win, text="Deux", variable=reponse, value="DEUX", command = cmd_reponse)
reponse_deux.pack(side=tk.LEFT, padx=5)

# Troisième bouton radio
reponse_trois = ttk.Radiobutton(win, text="Trois", variable=reponse, value="TROIS", command = cmd_reponse)
reponse_trois.pack(side=tk.LEFT, padx=5)

win.mainloop()
