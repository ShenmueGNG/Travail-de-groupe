import csv

with open("user.csv", encoding="utf-8") as f:
    users = list(csv.DictReader(f, delimiter=";", skipinitialspace=True))

with open("filmss.csv", encoding="utf-8") as f:
    films = list(csv.DictReader(f, delimiter=";", skipinitialspace=True))



def gestion_catalogue(pseudo, mdp):
    a=False
    for i in range(len(users)):
        if users[i]["pseudo"] == pseudo and users[i]["mdp"] == mdp:                                        # verification que le user et le mdp sont corrélés 
            a = True
            if users[i]["admin"] == "oui":
                print("Vous possedez 3 choix :")
                print()
                print("1: Ajouter un film")
                print("2: Modifier un film")
                print("3: Supprimer un film")

                choix = input("Choix : ")
                for i in range(len(films)):
                    if choix == "1":
                        titre = input("Titre du film à Ajouter : ")
                        annee = input("Année de publication du film :")
                        genre = input("Le genre du film :")
                        films.append({"titre": titre,"annee": annee,"genre": genre,"note_user": "","commentaire": ""})
                        with open("filmss.csv", "w", newline="", encoding="utf-8") as f:                       # je réécris le csv pour ajouter un  element dans le fichier csv
                            colonne = ["titre", "annee", "genre", "note_user", "commentaire" ]
                            writer = csv.DictWriter(f, fieldnames=colonne, delimiter=";")
                            writer.writeheader()
                            writer.writerows(films)
                            
                    if choix == "2":
                        a = input("Quel film voulez vous changer: ")
                        for i in range(len(films)):
                            if films[i]["titre"] == a:
                                films[i]["titre"] = input("Nouveau titre : ")
                                films[i]["annee"] = input("Nouvelle année : ")
                                films[i]["genre"] = input("Nouveau genre : ")
                                print("Film modifié.")
                                with open("filmss.csv", "w", newline="", encoding="utf-8") as f:                       # je réécris le csv après avoir modififer un film
                                    colonne = ["titre", "annee", "genre", "note_user", "commentaire" ]
                                    writer = csv.DictWriter(f, fieldnames=colonne, delimiter=";")
                                    writer.writeheader()
                                    writer.writerows(films)
                        
                    elif choix == "3":
                        titre = str(input("Titre du film à supprimer : "))
                        if films[i]["titre"] == titre:
                            films[i]["titre"] = ""
                            with open("filmss.csv", "w", newline="", encoding="utf-8") as f:                       # je réécris completement le csv après le fonction suivant ce que note_oeuvre renvoie
                                colonne = ["titre", "annee", "genre", "note_user", "commentaire" ]
                                writer = csv.DictWriter(f, fieldnames=colonne, delimiter=";")
                                writer.writeheader()
                                writer.writerows(films)
                            print("Film supprimé.")
                        else:
                            print("Film introuvable.")
                            return
                    if choix != "1" or "2" or "3":
                        return "Reste dans le programme, ou...."                                             # Je propose 3 choix et lui il me fait autrement, nan mais sérieux quoi !?
                

                
            else:
                return "Vous n'etes pas administrateur"                                                      #Si l'utilisateur n'est pas utilisateur il ne pourra pas toucher au programme
                

        
    if a == False:
        return "Une erreur s'est produite"                                                                        #la valeur a est ce qui verifie si le pseudo et  le mdp sont bon
                 
            
print(gestion_catalogue("EmmaMartin","M8Q1Z5R7"))
