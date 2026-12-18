solde = 250.00

try:
    montant = float(input("Montant du retrait : "))
    if montant <= 0:
        raise ValueError("Erreur : le montant doit être positif.")
    if montant > solde:
        raise ValueError("Erreur : fonds insuffisants.")
except ValueError as erreur:
    if "positif" in str(erreur) or "insuffisants" in str(erreur):
        print(erreur)
    else:
        print("Erreur : le montant doit être un nombre.")
else:
    solde = solde - montant
    print(f"Retrait effectué. Nouveau solde : {solde:.2f} $")
finally:
    print("Fin de la transaction.")