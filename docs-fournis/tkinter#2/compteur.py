# compteur.py
import tkinter as tk

def cmd_cliquer():
    # On incrémente le compteur
    compteur.set(compteur.get() + 1)
    # Mise à jour du texte affiché
    lbl_message.config(text=f"Nombre de clics = {compteur.get()}")

FONTE = ("Arial", 18, "bold")

win = tk.Tk()
win.title("Compteur de clics")

# Taille de la fenêtre
win.geometry("450x150")
win.resizable(False, False)

# Variable Tkinter pour stocker le compteur
compteur = tk.IntVar(value=0)

# Affichage du nombre de clics
lbl_message = tk.Label(win, text="Nombre de clics = 0", font=FONTE)
lbl_message.pack(padx=50, pady=10)

# Bouton cliquez
btn_cliquer = tk.Button(win, text="Cliquez ici", command=cmd_cliquer, font=FONTE)
btn_cliquer.pack(padx=100, pady=10)

win.mainloop()
