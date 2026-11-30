import csv

with open(r"\\srv-app\loqmaniili$\Mes documents\Telechargements\Base de donnée film\filmss.csv",
          "r", newline="", encoding="utf-8") as f:
    films = list(csv.DictReader(f, delimiter=","))


def gestion_catalogue(films, user):
    pseudo = input("Quel est votre pseudo ? ")

    for uti in user:
        if uti["pseudo"] == pseudo:
            if uti["admin"] == "oui":
                print("Choix 1, ajouter un film")
                print("Choix 2, supprimer un film")
                print("Choix 3, modifier un film")                            #Ici on demande 3 choix à l'utilisateur pour gérer le catalogue de films, s'il les choisit il s'offre trop possibilités pour gérer le catalogue de films pour un administrateur.
            
                choix = int(input("Que voulez-vous faire ? "))
                if choix == 1:
                    film = input("Quel film voulez-vous ajouter ?")
                    films.append({"titre": film, "annee": "", "genre": "", "note_user": "", "commentaire": ""})
                if choix == 2:
                    film = input("Quel film voulez-vous supprimer ?")            #On demande les choix a l'user pour que
                    films.remove({"titre": film, "annee": "", "genre": "", "note_user": "", "commentaire": ""})
                if choix == 3:
                    film = input("Quelle film voulez vous modifier ?")
                    if film not in films:
                        print("Le film n'existe pas dans le catalogue.")
                    else:
                        new_film = input("Quel est le nouveau nom du film ?")
                        index = films.index({"titre": film, "annee": "", "genre": "", "note_user": "", "commentaire": ""})
                        films[index] = {"titre": new_film, "annee": "", "genre": "", "note_user": "", "commentaire": ""}
                else:
                    print("Choix invalide.")
    

    with open(r'\\srv-app\loqmaniili$\Mes documents\Telechargements\Base de donnée film\filmss.csv', 'w', newline='', encoding='utf-8') as f:
        champs = ['titre', 'annee', 'genre', 'note_user', 'commentaire']
        writer = csv.DictWriter(f, fieldnames=champs)
        writer.writeheader()
        writer.writerows(films)
    gestion_catalogue(films, user)
