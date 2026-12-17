import random
import string



def generer_identifiants():
  print("===generateur d'identifiant et mot de passe===")
  prenom = input("entrez votre prenom:").strip().lower()
  nom = input("entrez votre nom:").strip().lower()
  annee = input("entrez votre annee:").strip()
  ville = input("entrez votre ville:").strip().lower()
# Formatage de l'identifiant
  identifiant=f"{prenom}.{nom}@{ville}.ca"
  #Génération d'un mot de passe sécurisé combinant des extraits et 4 caractère aléatoires
  caracter_speciaux="!@#$%"
  alphabet= string.ascii_letters+string.digits+caracter_speciaux
  aleatoire="".join(random.choices(alphabet, k=4))
  # Construction du mot de passe a partir d'extrait de texte
  mot_de_passe=f"{nom[:2]}{ville[:2]}{annee[-2:]}{aleatoire}"
  print("\n---RESULT---")
  print(f"Identifiant généré: {identifiant}")
  print(f"mot de passe sécurisé: {mot_de_passe}")
if __name__ == "__main__":
     generer_identifiants()