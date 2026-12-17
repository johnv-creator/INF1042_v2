import random
import time


def jeu_calcul_mental():
    print("=== JEU DE CALCUL MENTAL CHRONOMÉTRÉ ===")

    try:
        nb_questions = int(input("Combien de questions souhaitez-vous ? "))
    except ValueError:
        print("Veuillez entrer un nombre valide.")
        return

    bonnes_reponses = 0
    mauvaises_reponses = 0
    temps_total = 0.0
    operateurs = ['+', '-', '*']

    for i in range(1, nb_questions + 1):
        a = random.randint(1, 12)
        b = random.randint(1, 12)
        op = random.choice(operateurs)

        # Pour éviter les soustractions négatives superflues
        if op == '-' and a < b:
            a, b = b, a

        if op == '+':
            reponse_correcte = a + b
        elif op == '-':
            reponse_correcte = a - b
        else:
            reponse_correcte = a * b

        question_str = f"Question {i}/{nb_questions} : {a} {op} {b} = "

        # Chronométrage de la réponse (inspiré de time.png)
        start = time.time()
        try:
            reponse_utilisateur = int(input(question_str))
        except ValueError:
            reponse_utilisateur = None  # Comptera comme faux si ce n'est pas un nombre
        end = time.time()

        temps_reponse = end - start
        temps_total += temps_reponse

        if reponse_utilisateur == reponse_correcte:
            print(f"Correct ! (Temps : {temps_reponse:.2f} secondes)")
            bonnes_reponses += 1
        else:
            print(f"Incorrect. La réponse était {reponse_correcte}. (Temps : {temps_reponse:.2f} secondes)")
            mauvaises_reponses += 1

    # Calcul du temps moyen
    temps_moyen = temps_total / nb_questions if nb_questions > 0 else 0

    print("\n=== BILAN FINAL ===")
    print(f"Score final : {bonnes_reponses} / {nb_questions}")
    print(f"Bonnes réponses : {bonnes_reponses}")
    print(f"Mauvaises réponses : {mauvaises_reponses}")
    print(f"Temps moyen de réponse : {temps_moyen:.2f} secondes")


if __name__ == "__main__":
    jeu_calcul_mental()