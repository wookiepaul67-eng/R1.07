a = "impair"
b = "pair"
c = "négatif"
d = "positif"

val = int(input("Entrez un nombre entier :"))
if val > 0 :
    e = d
elif val < 0 :
    e = c
else :
    print("Votre valeur est nul")

if val % 2 != 0 :
    f = a
elif val % 2 == 0 :
    f = b
print(f"Votre valeur est {e} et {f}")