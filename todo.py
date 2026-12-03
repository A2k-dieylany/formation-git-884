# todo.py
import sys

taches = []

def ajouter_tache(titre):
    tache = {"titre": titre, "faite": False}
    taches.append(tache)
    print(f"Tâche ajoutée : {titre}")

def lister_taches():
    if not taches:
        print("Aucune tâche.")
        return
    for numero, tache in enumerate(taches, start=1):
        statut = "✔" if tache["faite"] else " "
        print(f"{numero}. [{statut}] {tache['titre']}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage : python todo.py [ajouter <titre> | lister]")
    elif sys.argv[1] == "ajouter" and len(sys.argv) > 2:
        ajouter_tache(sys.argv[2])
    elif sys.argv[1] == "lister":
        lister_taches()
    else:
        print("Commande inconnue.")