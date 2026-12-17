achats = [
    ("Liam", "Galaxy Battle", "PC", 59.99),
    ("Emma", "Speed Zone", "PlayStation", 49.99),
    ("Liam", "Pixel Quest", "Switch", 39.99),
    ("Noah", "Galaxy Battle", "PC", 59.99),
    ("Emma", "Sky Builder", "PC", 29.99),
    ("Olivia", "Speed Zone", "Xbox", 54.99),
    ("Liam", "Sky Builder", "PC", 29.99),
    ("Noah", "Pixel Quest", "Switch", 39.99),
]

print("Achats :")
for nom_client, titre_jeu, plateforme, prix in achats:
    print(f"{nom_client} a acheté {titre_jeu} sur {plateforme} pour {prix} $")

jeux_uniques = {titre for _, titre, _, _ in achats}
print("Jeux uniques :", jeux_uniques)

plateformes_uniques = {plateforme for _, _, plateforme, _ in achats}
print("Plateformes uniques :", plateformes_uniques)

total_depense = sum(prix for _, _, _, prix in achats)
print("Total dépensé :", round(total_depense, 2), "$")

depenses = {}
for nom_client, _, _, prix in achats:
    depenses[nom_client] = depenses.get(nom_client, 0) + prix
print("Dépenses par client :", depenses)

meilleur_client = max(depenses, key=depenses.get)
print("Client qui a dépensé le plus :", meilleur_client, round(depenses[meilleur_client], 2), "$")

compte_jeux = {}
for _, titre_jeu, _, _ in achats:
    compte_jeux[titre_jeu] = compte_jeux.get(titre_jeu, 0) + 1
print("Achats par jeu :", compte_jeux)

print("Achats sur PC :")
for nom_client, titre_jeu, plateforme, prix in achats:
    if plateforme == "PC":
        print(f"{nom_client} - {titre_jeu} - {prix} $")

jeu_plus_achete = max(compte_jeux, key=compte_jeux.get)
print("Résumé final :")
print("Nombre total d'achats :", len(achats))
print("Jeux uniques :", jeux_uniques)
print("Plateformes uniques :", plateformes_uniques)
print("Client qui a dépensé le plus :", meilleur_client)
print("Jeu le plus acheté :", jeu_plus_achete, f"({compte_jeux[jeu_plus_achete]} fois)")