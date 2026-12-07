import csv

with open("users.csv", encoding="utf-8") as f:
    users = list(csv.DictReader(f, delimiter=";", skipinitialspace=True))               #Dans ces deux ligne j'appelles les fichier csv utilent quant a la creation du programme en lui meme

with open("films.csv", encoding="utf-8") as f:
    films = list(csv.DictReader(f, delimiter=";", skipinitialspace=True))               

def note_oeuvre(pseudo, films, avis):
    titre = input("Quel film voulez-vous noter ? ")                                   #Ici je crée une fonction qui donnera la note qu'un utilisateur a sur un film
     
    film_inexistant = False
    for film in films:
        if film["titre"] != titre:                                                     #Je vérifie explicitement si le film a bien été
            film_inexistant = True
            break
        else:
            demande=float(input("Quelle note voulez-vous attribuer à ce film"))         #Je demande quelle note je veux attribuer au film, puis je verifie que la note attribuée est comprise entre 1 et 5
            if demande < 1 or demande > 5:
                print("La note doit être comprise entre 1 et 5")
                return
            if pseudo not in avis:                                                       #Je prends en compte la possibilite que l'user n'a pas d'avis
                avis[pseudo] = {}
            else:
                avis[pseudo] = demande
                return ("Vous avez attribué la note de", demande, "à", film,".")
    
    return ("Le film est inexistant")                                                  #Verifie le 

with open("user.csv", "w", newline="", encoding="utf-8") as f:                       # je réécris completement le csv après le fonction suivant ce que note_oeuvre renvoie
        champs = ["id_user", "pseudo", "identifiant", "admin" ]
        writer = csv.DictWriter(f, fieldnames=champs, delimiter=";")
        writer.writeheader()
        writer.writerows(users)
