import tkinter as tk

def cmd_afficher():
    # Récupération du texte
    txt = reponse.get()
    if txt != '':
        # Affichage du texte dans la console
        print('texte : ' + txt)
        # Effacement du texte
        reponse.set('')
    else:
        print('Aucun texte')

win = tk.Tk()
win.title('Saisir du texte')

tk.Label(win, text="Votre texte").pack(side=tk.LEFT, padx=20)

# Variable contenant la réponse
reponse = tk.StringVar()

# Entrée associée à la variable contenant la réponse
ent_reponse = tk.Entry(win, textvariable=reponse)
ent_reponse.pack(side=tk.LEFT)

# Bouton Afficher
btn_afficher = tk.Button(win, text="Afficher")
btn_afficher.configure(command=cmd_afficher)
btn_afficher.pack(side=tk.LEFT, padx=20, pady=10)

win.mainloop()
