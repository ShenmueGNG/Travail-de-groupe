import csv

with open("user.csv", encoding="utf-8") as f:
    users = list(csv.DictReader(f, delimiter=";", skipinitialspace=True))

with open("filmss.csv", encoding="utf-8") as f:
    films = list(csv.DictReader(f, delimiter=";", skipinitialspace=True))






def gestion_catalogue(films, user):
    if user["admin"] != "oui":
        print("Tu n'es pas administrateur.")
        return

    print("Vous possedez 3 choix :")
    print()
    print("1: Ajouter un film")
    print("2: Modifier un film")
    print("3: Supprimer un film")

    choix = input("Choix : ")

    for film in films:
        if choix == "1":
            titre = input("Titre du film à Ajouter : ")
            aneee = input("Année de publication du film :")
            genre = input("Le genre du film :")
            film = {"titre": titre,"annee": annee,"genre": genre,"note_user": "","commentaire": ""}
            films.append(film)
            
        if choix == "2":
            film["titre"] = input("Nouveau titre : ")
            film["annee"] = input("Nouvelle année : ")
            film["genre"] = input("Nouveau genre : ")
            print("Film modifié.")
            
        elif choix == "3":
            titre = input("Titre du film à supprimer : ")
            for film in films:
                if film["titre"] == titre:
                    films.remove(film)
                    print("Film supprimé.")
                    break
        else:
            print("Choix invalide.")
            return
    else:
        print("Film introuvable.")
        return

with open("filmss.csv", "w", newline="", encoding="utf-8") as f:
    colonnes = ["titre", "annee", "genre", "note_user", "commentaire"]
    writer = csv.DictWriter(f, fieldnames=colonnes, delimiter=";")
    writer.writeheader()
    writer.writerows(films)
