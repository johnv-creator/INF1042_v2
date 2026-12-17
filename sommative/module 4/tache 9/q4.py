inventaire = {
    "stylos": 24,
    "cahiers": 15,
    "gommes": 10,
}

print("Quantité de cahiers :", inventaire["cahiers"])

inventaire["marqueurs"] = 18
inventaire["stylos"] = 30
del inventaire["gommes"]

for produit, quantite in inventaire.items():
    print(f"{produit} : {quantite}")

print("Total d'articles :", sum(inventaire.values()))