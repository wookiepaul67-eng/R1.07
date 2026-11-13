import random

x = random.randint(0, 100)
essai = -1
compteur = 0

while essai != x:
    essai = int(input("Devinez le nombre mystère (entre 0 et 100) : "))
    compteur += 1
    if essai < x:
        print("C'est plus grand !")
    elif essai > x:
        print("C'est plus petit !")
    else:
        print(f"Bravo ! Vous avez trouvé en {compteur} tour(s).")