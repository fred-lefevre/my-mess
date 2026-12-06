import os

def fichier_existe(f):
    """Vérification de l'existence du fichier f.
    Retourne True si le fichier existe, sinon retourne False
    """
    return os.path.isfile(f)

# Chemin vers le fichier considéré.
FICHIER = "info.txt"

while True:
    print("""
Action :
a ... Ajouter du texte
c ... Créer le fichier
l ... Lire le contenu du fichier
q ... Quitter
s ... Supprimer le fichier
v ... Vider le fichier""")
    choix = input("? ").lower()
    if choix == 'q':
        break
    elif choix == 'c':
        if fichier_existe(FICHIER):
            print(f"Le fichier \"{FICHIER}\" existe déjà")
            continue
        # Ouverture en mode "w" (write) :
        # Comme le fichier n'existe pas, il est créé
        fic = open(FICHIER, "w", encoding="utf8")
        fic.close()
        print(f"Le fichier \"{FICHIER}\" a été créé !")
    elif choix == 'a':
        if not fichier_existe(FICHIER):
            print(f"Le fichier \"{FICHIER}\" n'existe pas")
            continue
        texte = input("Texte à stocker : ")
        # Ouverture en mode "a" (append) : le texte sera
        # ajouté à la fin du texte dejà contenu dans le fichier.
        fic = open(FICHIER, "a", encoding="utf8")
        # "\n" est le caractère de fin de ligne
        fic.write(texte + "\n")
        # Fermeture du fichier
        fic.close()
        print(f"Le texte \"{texte}\" a été ajouté !")
    elif choix == 'l':
        if not fichier_existe(FICHIER):
            print(f"Le fichier \"{FICHIER}\" n'existe pas")
            continue
        print(f"Contenu du fichier \"{FICHIER}\" :")
        fic = open(FICHIER, "r", encoding="utf8")
        contenu = fic.read()
        fic.close()
        print(contenu)
    elif choix == "s":
        if not fichier_existe(FICHIER):
            print(f"Le fichier \"{FICHIER}\" n'existe pas")
            continue
        try:
            os.remove(FICHIER)
            print(f"Le fichier \"{FICHIER}\" a été supprimé !")
        except:
            print(f"Echec de la suppression du fichier \"{FICHIER}\"")
    elif choix == "v":
        if not fichier_existe(FICHIER):
            print(f"Le fichier \"{FICHIER}\" n'existe pas")
            continue
        # Ouverture en mode "w" (write) :
        # Comme le fichier existe déjà, il est vidé
        fic = open(FICHIER, "w", encoding="utf8")
        fic.close()
        print(f"Le fichier \"{FICHIER}\" a été vidé !")
    else:
        print("Choix inconnu")
print("Bye")
