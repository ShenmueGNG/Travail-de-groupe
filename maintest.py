import add_user_file
import csv
#test fonction add_user
with open("BDD_utilisateurs", "r", newline="", encoding="utf-8") as f:
    comptes = list(csv.DictReader(f, delimiter=";"))

print(comptes)


add_user_file.add_user("test1.1","test1.2",False)

with open("BDD_utilisateurs", "r", newline="", encoding="utf-8") as f:
    comptes = list(csv.DictReader(f, delimiter=";"))

print(comptes)
""
"____________________________________________________________________________"