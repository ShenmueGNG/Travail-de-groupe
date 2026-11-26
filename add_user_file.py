import csv
def add_user(pseudo,mdp,admin):
    with open("BDD_utilisateurs", "r", newline="", encoding="utf-8") as f:
        liste_comptes = list(csv.DictReader(f, delimiter=";")) #defini toute les valeurs de fichier BDD_utilisateurs dans la variable liste_comptes sous la forme d'une liste de dict
    
    for i in range(len(liste_comptes)):    #verifie que le pseudo n'est pas deja pris
        if pseudo==liste_comptes[i]["pseudo"]:
            return print("pseudo deja pris")

    nouveau_compte = {"pseudo":pseudo,"mdp":mdp,"admin":admin}


    with open("BDD_utilisateurs", "a", newline="", encoding="utf-8") as f:
        compte = csv.DictWriter(f, fieldnames=["pseudo","mdp","admin"], delimiter=";")
        compte.writerows([nouveau_compte])