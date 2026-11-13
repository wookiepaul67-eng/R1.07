inf_10 = 0
entre_10_15 = 0
sup_15 = 0

for i in range(10):
    note = float(input(f"Entrez la valeur {i + 1} (entre 0 et 20) : "))
    while note < 0 or note > 20:
        note = float(input("Erreur. Entrez une valeur comprise entre 0 et 20 : "))

    if note < 10:
        inf_10 += 1
    elif note < 15:
        entre_10_15 += 1
    else:
        sup_15 += 1

print("Strictement inférieur à 10 :", inf_10)
print("Supérieur ou égal à 10 et inférieur à 15 :", entre_10_15)
print("Supérieur ou égal à 15 :", sup_15)