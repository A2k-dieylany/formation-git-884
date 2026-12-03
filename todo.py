# todo.py
import json
import os
import sys

FICHIER = "taches.json"

def charger_taches():
    if not os.path.exists(FICHIER):
        return []
    with open(FICHIER, "r", encoding="utf-8") as f:
        return json.load(f)

def sauvegarder_taches(taches):
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(taches, f, ensure_ascii=False, indent=2)

def ajouter_tache(titre):
    taches = charger_taches()
    taches.append({"titre": titre, "faite": False})
    sauvegarder_taches(taches)
    print(f"Tâche ajoutée : {titre}")

def lister_taches():
    taches = charger_taches()
    if not taches:
        print("Aucune tâche.")
        return
    for numero, tache in enumerate(taches, start=1):
        statut = "✔" if tache["faite"] else " "
        print(f"{numero}. [{statut}] {tache['titre']}")

def terminer_tache(numero):
    taches = charger_taches()
    if numero < 1 or numero > len(taches):
        print(f"Erreur : la tâche {numero} n'existe pas.")
        return
    taches[numero - 1]["faite"] = True
    sauvegarder_taches(taches)
    print(f"Tâche {numero} terminée : {taches[numero - 1]['titre']}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage : python todo.py [ajouter <titre> | lister | terminer <numero>]")
    elif sys.argv[1] == "ajouter" and len(sys.argv) > 2:
        ajouter_tache(sys.argv[2])
    elif sys.argv[1] == "lister":
        lister_taches()
    elif sys.argv[1] == "terminer" and len(sys.argv) > 2:
        if sys.argv[2].isdigit():
            terminer_tache(int(sys.argv[2]))
        else:
            print("Erreur : le numéro doit être un nombre entier.")