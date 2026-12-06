import tkinter as tk

# Fonction qui sera associée au bouton "Action"
def cmd_afficher_console():
    print("Coucou")

win = tk.Tk()
win.title('Bouton & Action')

# Bouton écrire
# L'argument nommé "command" permet d'associer une fonction au bouton :
# Lors d'un clic utilisateur, la fonction "cmd_afficher_console" s'exécute.
btn_ecrire = tk.Button(win, text='Écrire', command=cmd_afficher_console)
btn_ecrire.pack(padx=150, pady=30)

win.mainloop()
