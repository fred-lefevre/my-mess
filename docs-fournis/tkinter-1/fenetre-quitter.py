import tkinter as tk

def cmd_quitter():
    # Arrêt de la boucle événementielle
    win.quit()
    # Destruction de la fenêtre et de ses composants
    win.destroy()

win = tk.Tk()
win.title('Bouton & Quitter')

btn_quitter = tk.Button(win, text='Quitter', command=cmd_quitter)
btn_quitter.pack(padx=150, pady=30)

win.mainloop()
