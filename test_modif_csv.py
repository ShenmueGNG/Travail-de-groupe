import csv
"""
with open("BDD_jeux", "r", newline="", encoding="utf-8") as f:
    jeux = list(csv.DictReader(f, delimiter=","))


print(jeux)
print("________________________________________________________")
jeux.append({'titre': 'Zelda', 'annee': '1990', 'genre': 'RPG', 'note_user': '8.3'})
print(jeux)
lignes=[{'titre': 'Zelda', 'annee': '1990', 'genre': 'RPG', 'note_user': '8.3'}]

with open("BDD_jeux", "w", newline="", encoding="utf-8") as f:
    ecrivain = csv.DictWriter(f, fieldnames=["titre","annee","genre","note_user","commentaire"], delimiter=",")
    ecrivain.writeheader()
    ecrivain.writerows(lignes)
"""

""" ECRASE TOUTE LES DONNE DU FICHIER AVEC LES MEMES DONNES + LES NOUVELLES
with open("BDD_utilisateurs", "r", newline="", encoding="utf-8") as f:
    comptes = list(csv.DictReader(f, delimiter=";"))

print(comptes)
print("________________________________________________________")
nouveau_compte={"pseudo":"barry","mdp":"cab","admin":False}
comptes.append(nouveau_compte)
print(comptes)
print("________________________________________________________")
nouveau_compte2={"pseudo":"benry","mdp":"abc","admin":True}
comptes.append(nouveau_compte2)
print(comptes)

with open("BDD_utilisateurs", "w", newline="", encoding="utf-8") as f:
    compte = csv.DictWriter(f, fieldnames=["pseudo","mdp","admin"], delimiter=";")
    compte.writeheader()
    compte.writerows([comptes[i] for i in range(len(comptes))])
    """

"AJOUTE UNE NOUVELLE LIGNE"
with open("BDD_utilisateurs", "r", newline="", encoding="utf-8") as f:
    comptes = list(csv.DictReader(f, delimiter=";"))

nouveau_compte={"pseudo":"edazdbarry","mdp":"cab","admin":False}

with open("BDD_utilisateurs", "a", newline="", encoding="utf-8") as f:
    compte = csv.DictWriter(f, fieldnames=["pseudo","mdp","admin"], delimiter=";")
    compte.writerows([nouveau_compte])