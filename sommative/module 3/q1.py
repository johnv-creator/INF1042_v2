def calculer_temps_annee():
    jours = 365
    heures_par_jour = 24
    minutes_par_heure = 60
    secondes_par_minute = 60

    total_heures = jours * heures_par_jour
    total_minutes = total_heures * minutes_par_heure
    total_secondes = total_minutes * secondes_par_minute

    print("    CALCUL DU TEMPS DANS UNE ANNÉE (365 jours)   ")
    print(f"Nombre d'heures : {total_heures} heures")
    print(f"Nombre de minutes : {total_minutes} minutes")
    print(f"Nombre de secondes : {total_secondes} secondes")


if __name__ == "  main  ":
    calculer_temps_annee()