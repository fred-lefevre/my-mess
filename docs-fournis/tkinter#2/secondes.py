# secondes.py
import tkinter as tk

def cmd_mettre_a_jour():
    # On incrémente le compteur
    compteur.set(compteur.get() + 1)
    # Mise à jour du texte affiché
    lbl_message.config(text=f"Secondes = {compteur.get()}")
    # Nouvelle commande à effectuer
    win.after(1000, cmd_mettre_a_jour)

FONTE = ("Arial", 18, "bold")

win = tk.Tk()
win.title("Compteur de secondes")

# Taille de la fenêtre
win.geometry("300x75")
win.resizable(False, False)

# Variable Tkinter pour stocker le compteur
compteur = tk.IntVar(value=0)

# Affichage du nombre nombre de secondes écoulées
lbl_message = tk.Label(win, text="Secondes = 0", font=FONTE)
lbl_message.pack(padx=50, pady=10)

win.after(1000, cmd_mettre_a_jour)

win.mainloop()
