liste_a = ["Batterie", "Basse", "Piano", "Basse", "Guitare", "Batterie"]
liste_b = ["Piano", "Voix", "Guitare", "Synthé", "Piano"]

ensemble_a = set(liste_a)
ensemble_b = set(liste_b)

print("Uniques liste A :", ensemble_a)
print("Uniques liste B :", ensemble_b)
print("Dans les deux listes :", ensemble_a & ensemble_b)
print("Dans une seule liste :", ensemble_a ^ ensemble_b)
print("Tous les instruments :", ensemble_a | ensemble_b)