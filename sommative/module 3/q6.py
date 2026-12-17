def calculer_stationnement():
    print("=== CALCULATEUR DE FRAIS DE STATIONNEMENT ===")

    try:
        heures = float(input("Entrez le nombre d'heures de stationnement : "))
        if heures < 0:
            print("Le nombre d'heures ne peut pas être négatif.")
            return
    except ValueError:
        print("Veuillez entrer un nombre valide.")
        return

    electrique_input = input("Votre véhicule est-il électrique ? (oui/non) : ").strip().lower()
    est_electrique = (electrique_input in ['oui', 'o', 'yes', 'y'])

    # Tarif de base : 3.00$ par heure, plafonné à 25.00$ max
    tarif_horaire = 3.00
    frais_base = heures * tarif_horaire

    if frais_base > 25.00:
        frais_base = 25.00

    # Rabais de 25% pour les voitures électriques
    rabais = 0.0
    if est_electrique:
        rabais = frais_base * 0.25

    total_final = frais_base - rabais

    print("\n--- FACTURE DE STATIONNEMENT ---")
    print(f"Durée : {heures} heures")
    print(f"Véhicule électrique : {'Oui' if est_electrique else 'Non'}")
    print(f"Frais de base : {frais_base:.2f} $")
    if est_electrique:
        print(f"Rabais véhicule électrique (25%) : -{rabais:.2f} $")
    print(f"Total à payer : {total_final:.2f} $")


if __name__ == "__main__":
    calculer_stationnement()