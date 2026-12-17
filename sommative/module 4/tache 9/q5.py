eleves = [
    {"nom": "Ava", "niveau": 12, "activites": ["programmation", "robotique", "mathématiques"]},
    {"nom": "Liam", "niveau": 11, "activites": ["robotique", "sport"]},
    {"nom": "Emma", "niveau": 12, "activites": ["musique", "programmation"]},
    {"nom": "Noah", "niveau": 10, "activites": ["sport", "théâtre", "musique", "robotique"]},
]

print("Élèves :")
for eleve in eleves:
    print("-", eleve["nom"])

print("Élèves de 12e année :")
for eleve in eleves:
    if eleve["niveau"] == 12:
        print("-", eleve["nom"])

activites_uniques = set()
for eleve in eleves:
    for activite in eleve["activites"]:
        activites_uniques.add(activite)
print("Activités uniques :", activites_uniques)

plus_actif = max(eleves, key=lambda eleve: len(eleve["activites"]))
print("Plus d'activités :", plus_actif["nom"], "avec", len(plus_actif["activites"]), "activités")

compte_robotique = 0
for eleve in eleves:
    if "robotique" in eleve["activites"]:
        compte_robotique += 1
print("Élèves en robotique :", compte_robotique)