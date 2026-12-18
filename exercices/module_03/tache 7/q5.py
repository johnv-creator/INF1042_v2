import math


def aire_cercle(diametre):
    rayon = diametre / 2
    aire = math.pi * rayon ** 2
    return aire


diametre = float(input("Entre le diamètre du cercle : "))
resultat = aire_cercle(diametre)
print(f"L'aire du cercle de diamètre {diametre} est {resultat:.2f}")