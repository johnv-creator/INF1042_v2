nom = input("Quel est ton nom ? ")
if 8 <= len(nom) <= 12:
    print("Nom valide :", nom)
else:
    print("Erreur : le nom doit contenir entre 8 et 12 caractères.")