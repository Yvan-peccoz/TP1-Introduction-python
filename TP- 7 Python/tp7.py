# ExO 1
def exo1(ventes={"Dupont":14, "Hervy":19, "Geoffroy":15, "Layec":21}):
    compteur = 0
    max_ = 0
    bestseller = ""
    print(ventes)
    for i, j in ventes.items():
        compteur += j
        if j > max_:
            max_ = j
            bestseller = i
    print(f"Le total des ventes est de {compteur} et le meilleurs vendeur est {bestseller} avec {max_} ventes")
    return compteur, bestseller
exo1()