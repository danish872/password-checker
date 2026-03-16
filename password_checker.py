# password_checker.py

# Demande à l'utilisateur de saisir un mot de passe
password = input("Entre un mot de passe : ")

# Vérifie la longueur
length = len(password)

# Vérifie la présence de majuscules et minuscules
has_upper = any(char.isupper() for char in password)
has_lower = any(char.islower() for char in password)

# Vérifie la présence de chiffres
has_digit = any(char.isdigit() for char in password)

# Vérifie la présence de caractères spéciaux
special_characters = "!@#$%^&*()-_+="
has_special = any(char in special_characters for char in password)

# Calcul du score (1 point pour chaque critère rempli)
score = 0
if length >= 8:
    score += 1
if has_upper:
    score += 1
if has_lower:
    score += 1
if has_digit:
    score += 1
if has_special:
    score += 1

# Détermine la force du mot de passe
if score <= 2:
    strength = "Faible"
elif score == 3:
    strength = "Moyen"
elif score == 4:
    strength = "Fort"
else:
    strength = "Très fort"

# Affiche le résultat
print("Force du mot de passe :", strength)

# Conseils personnalisés
if not has_upper:
    print("- Ajouter une majuscule")
if not has_lower:
    print("- Ajouter une minuscule")
if not has_digit:
    print("- Ajouter un chiffre")
if not has_special:
    print("- Ajouter un caractère spécial")
if length < 8:
    print("- Allonger le mot de passe (8 caractères minimum)")
