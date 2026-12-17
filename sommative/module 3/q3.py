def calculer_facture():
    print("=== CALCULATEUR DE FACTURE AVEC RABAIS ===")
    try:
        montant_initial = float(input("Entrez le montant de la facture ($) : "))
    except ValueError:
        print("Veuillez entrer un montant valide.")
        return

    # Application du rabais selon le montant
    if montant_initial < 50:
        pourcentage_rabais = 0.0
    elif 50 <= montant_initial <= 100:
        pourcentage_rabais = 5.0  # 5% de rabais
    else:
        pourcentage_rabais = 10.0 # 10% de rabais

    montant_rabais = montant_initial * (pourcentage_rabais / 100)
    apres_rabais = montant_initial - montant_rabais

    # Ajout des taxes (par exemple 15% de taxes combinées)
    taux_taxes = 0.15
    montant_taxes = apres_rabais * taux_taxes
    total_final = apres_rabais + montant_taxes

    print("\n--- FACTURE DÉTAILLÉE ---")
    print(f"Montant initial : {montant_initial:.2f} $")
    print(f"Rabais appliqué ({pourcentage_rabais}%) : -{montant_rabais:.2f} $")
    print(f"Sous-total après rabais : {apres_rabais:.2f} $")
    print(f"Taxes (15%) : +{montant_taxes:.2f} $")
    print(f"Total à payer : {total_final:.2f} $")

if __name__ == "__main__":
    calculer_facture()