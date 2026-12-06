import tkinter as tk

# Création la fenêtre principale de l'application
win = tk.Tk()

# Définit le contenu de la barre de titre de la fenêtre
win.title('Un titre')

# Création d'un Label texte associé à la fenêtre
# C'est un widget
lbl_message = tk.Label(win, text="Bonjour ! comment ca va ?")

# Postionnement du widget avec le gestionnaire "pack"
# padx : 100 px de marge horizontale (gauche et droite)
# pady : 10px de marge vertical (haut et bas)
lbl_message.pack(padx=100, pady=10)

# Message dans la console
print("Démarrage de la boucle événemetielle …")

# Démarrage effectif de la boucle
win.mainloop()
