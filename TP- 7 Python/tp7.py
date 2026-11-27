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
    return compteur, bestseller
#print(exo1())

chaine = """213615200;BESNIER;JEAN
213565488;DUPOND;MARC
214665555;DURAND;JULIE"""
def exo2(txt):
    dico = {}
    for ligne in txt.split("\n"):
        nid, nom, prenom = ligne.split(";")
        #print(nid, nom, prenom)
        dico[nid] = (nom, prenom)
    print(dico)
exo2(chaine)