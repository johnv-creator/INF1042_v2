matchs = (
    ("Tigres", "Lynx", 25, 18),
    ("Aigles", "Panthères", 22, 25),
    ("Tigres", "Panthères", 25, 23),
    ("Lynx", "Aigles", 19, 25),
    ("Tigres", "Aigles", 21, 25),
    ("Lynx", "Panthères", 25, 20),
)

victoires = {}
defaites = {}
points = {}

for equipe1, equipe2, score1, score2 in matchs:
    for equipe in (equipe1, equipe2):
        if equipe not in victoires:
            victoires[equipe] = 0
            defaites[equipe] = 0
            points[equipe] = 0

    points[equipe1] += score1
    points[equipe2] += score2

    if score1 > score2:
        print(f"Les {equipe1} ont battu les {equipe2} par {score1} à {score2}.")
        victoires[equipe1] += 1
        defaites[equipe2] += 1
    else:
        print(f"Les {equipe2} ont battu les {equipe1} par {score2} à {score1}.")
        victoires[equipe2] += 1
        defaites[equipe1] += 1

print()
for equipe in victoires:
    print(equipe, ":", victoires[equipe], "victoires,", points[equipe], "points au total")

meilleure_victoires = max(victoires, key=victoires.get)
meilleure_points = max(points, key=points.get)
print()
print("Équipe avec le plus de victoires :", meilleure_victoires)
print("Équipe avec le plus de points :", meilleure_points)

print()
for equipe in victoires:
    if victoires[equipe] > defaites[equipe]:
        bilan = "plus de victoires que de défaites"
    elif victoires[equipe] == defaites[equipe]:
        bilan = "autant de victoires que de défaites"
    else:
        bilan = "plus de défaites que de victoires"
    print(equipe, "a terminé le tournoi avec", bilan + ".")