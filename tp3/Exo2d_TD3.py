X = float(input("Entrez un nombre X supérieur à 1 : "))
somme = 0
N = 0

while somme + (N + 1) <= X:
    N += 1
    somme += N

print("Le plus grand nombre N recherché est :", N)