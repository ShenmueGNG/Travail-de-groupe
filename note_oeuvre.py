import csv

with open(r"\\srv-app\loqmaniili$\Mes documents\Telechargements\Base de donnée film\user.csv", "r", newline="", encoding="utf-8") as i:
    user = list(csv.DictReader(i, delimiter=","))

def note_oeuvre(pseudo, films, avis):
    film = input("Quel film voulez-vous noter ?")
    if film not in films:
        print("Ce film est inexistant")
    else:
        demande=float(input("Quelle note voulez-vous attribuer à ce film"))
        if demande < 1 or demande > 5:
            print("La note doit être comprise entre 1 et 5")
            return
        if pseudo not in avis:
            avis[pseudo][film] = {}
        else:
            avis[pseudo][film] = demande
            print("Vous avez attribué la note de", demande, "à", film,".")
    
    with open(r"\\srv-app\loqmaniili$\Mes documents\Telechargements\Base de donnée film\user.csv",
            "w", newline="", encoding="utf-8") as f:
        champs = ["pseudo", "film", "note"]
        writer = csv.DictWriter(f, fieldnames=champs)
        writer.writeheader()
        for pseudo, films in avis.items():
            for film, note in films.items():
                writer.writerow({"pseudo": pseudo, "film": film, "note": note})
