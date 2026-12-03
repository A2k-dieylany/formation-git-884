# todo.py
taches = []

def ajouter_tache(titre):
    tache = {"titre": titre, "faite": False}
    taches.append(tache)
    print(f"Tâche ajoutée : {titre}")

if __name__ == "__main__":
    ajouter_tache("Finir le ticket 884")
    ajouter_tache("Préparer le Daily")
    print(taches)