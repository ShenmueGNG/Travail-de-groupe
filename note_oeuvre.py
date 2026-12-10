import csv

with open("user.csv", encoding="utf-8") as f:
    users = list(csv.DictReader(f, delimiter=";"))               #Dans ces deux ligne j'appelles les fichier csv utilent quant a la creation du programme en lui meme

with open("filmss.csv", encoding="utf-8") as f:
    films = list(csv.DictReader(f, delimiter=";"))               

def note_oeuvre(note_oeuvre=int,titre=str):                            #Ici je crée une fonction qui donnera la note qu'un utilisateur a sur un film
    for i in range(len(films)):
            if films[i]["titre"] == titre:                                                    #Je vérifie explicitement si le film a bien été        #Je demande quelle note je veux attribuer au film, puis je verifie que la note attribuée est comprise entre 1 et 5
                if note_oeuvre < 1 or note_oeuvre > 5:
                    print("La note doit être comprise entre 1 et 5")
                    return
                else:
                    films[i]["note_user"] = films[i]["note_user"] + str(note_oeuvre)
                    with open("filmss.csv", "w", newline="", encoding="utf-8") as f:                       # je réécris completement le csv après le fonction suivant ce que note_oeuvre renvoie
                        colonne = ["titre", "annee", "genre", "note_user", "commentaire" ]
                        writer = csv.DictWriter(f, fieldnames=colonne, delimiter=";")
                        writer.writeheader()
                        writer.writerows(films)
                    return ("Vous avez attribué la note de", note_oeuvre, "à", films[i]["titre"],".")
                        

                                              
    
    
