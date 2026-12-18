try:
    age = int(input("Quel est ton âge ? "))
    if age < 0:
        raise ValueError("Erreur : l'âge ne peut pas être négatif.")
except ValueError as erreur:
    if "négatif" in str(erreur):
        print(erreur)
    else:
        print("Erreur : l'âge doit être un nombre entier.")
else:
    print(f"Vous avez {age} ans.")
finally:
    print("Fin du programme.")