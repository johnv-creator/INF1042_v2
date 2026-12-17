import random


def simulation_tirages():
    print("=== SIMULATION STATISTIQUE DE TIRAGES ===")

    try:
        nb_tirages = int(input("Combien de tirages souhaitez-vous effectuer ? (ex: 1000) : "))
    except ValueError:
        print("Veuillez entrer un nombre entier valide.")
        return

    # Initialisation des compteurs pour chaque chiffre de 1 à 4
    compteurs = {1: 0, 2: 0, 3: 0, 4: 0}

    # Simulation des tirages
    for _ in range(nb_tirages):
        tirage = random.randint(1, 4)
        compteurs[tirage] += 1

    print(f"\n--- RÉSULTATS POUR {nb_tirages} TIRAGES ---")
    for chiffre in range(1, 5):
        frequence = compteurs[chiffre]
        pourcentage = (frequence / nb_tirages) * 100 if nb_tirages > 0 else 0
        print(f"Chiffre {chiffre} : {frequence} fois ({pourcentage:.2f}%)")


if __name__ == "__main__":
    simulation_tirages()