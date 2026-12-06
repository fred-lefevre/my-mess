import tkinter as tk

def cmd_modifier():
    # Récupération du choix
    val = choix.get()
    if val == 1:
        print('Case cochée')
    else:
        print('Case decochée')

win = tk.Tk()
win.title('Case à cocher')
win.minsize(300, 100)

# Variable contenant la réponse
choix = tk.IntVar()

# Case à cocher
ent_choix = tk.Checkbutton(win, text="Votre choix")
ent_choix.configure(variable = choix)
ent_choix.configure(command = cmd_modifier)
ent_choix.pack(side=tk.TOP, pady=20)

win.mainloop()
