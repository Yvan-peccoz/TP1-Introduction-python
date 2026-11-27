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
#exo2(chaine)

def exo3(lst=["Alice", "Bob", "Charlie"]):
    dico = {}
    lst = "".join(lst)
    lst = lst.lower()
    lst = sorted(lst)
    #print(lst)
    i_prev = ""
    for i in lst:
        if i == i_prev:
            dico[i] += 1
        else:
            dico[i] = 1
        i_prev = i
    return dico
#print(exo3())

#----------EXO 4
# Dictionnaire 1 : tarif de base[profil][nb_accidents (0, 1, 2, 3 = "plus de 2")]
# profil 0 = moins de 25 ans ET permis < 2 ans
# profil 1 = intermédiaire (un seul des deux critères rempli)
# profil 2 = 25 ans ou plus ET permis >= 2 ans
tarifs = {
    0: ["Rouge",  "Refus",  "Refus", "Refus"],
    1: ["Orange", "Rouge",  "Refus", "Refus"],
    2: ["Vert",   "Orange", "Rouge", "Refus"],
}

# Dictionnaire 2 : améliorations liées à la fidélité
ameliorations = {"Rouge": "Orange", "Orange": "Vert", "Vert": "Bleu"}

def assurance(age, annee_permis, nb_accidents, anciennete):
    anomalie = (anciennete < 0 or age < 16 or anciennete < annee_permis)
    if anomalie:
        return "Anomalie"
    profil = (age >= 25) + (anciennete_permis >= 2)
    tarif = tarifs[profil][min(nb_accidents, 3)]
    if anciennete > 1:
        tarif = ameliorations.get(tarif, tarif)
    return tarif
def assurance_usagers():
    for i in range((int(input("nb usager?")))):
        age = int(input("age? "))
        annee_permis = int(input("année permis?"))
        nb_accidents = int(input("nb accident? "))
        anciennete = int(input("ancienneté?"))
        print(assurance(age, annee_permis, nb_accidents, anciennete))
print(assurance_usagers())