try:
    note1 = float(input("Entre la première note sur 100 : "))
    note2 = float(input("Entre la deuxième note sur 100 : "))
    if note1 < 0 or note1 > 100 or note2 < 0 or note2 > 100:
        raise ValueError("Erreur : la note doit être entre 0 et 100.")
except ValueError as erreur:
    if "entre 0 et 100" in str(erreur):
        print(erreur)
    else:
        print("Erreur : les notes doivent être des nombres.")
else:
    moyenne = (note1 + note2) / 2
    print(f"La moyenne est de {moyenne:.2f} sur 100.")
finally:
    print("Fin du programme.")