#exo 1
def exo1(L1 = [0]*3):
    print(type(L1), id(L1))
    for i in L1:
        print(id(i))
    L1[1] +=1
    print("---------------")
    for i in L1:
        print(id(i))
    print(type(L1), id(L1))
    #Seul l'id 1 de la liste a changer de location ainsi chaque elem = 1 endroit precis
    print("---------------")
    chaine = "machaine"
    for i in chaine:
        print(id(i))
    #Pareil chaque char  = un espace dedié dans la memoire
# exo1()

def ajouter_elt(lst, elt):
    lst.append(elt)
    return lst
#lst1 = [0,1,2]
#lst2 = ajouter_elt(lst1, len(lst1))
#print(lst1, id(lst1), type(lst1))
#print(lst2, id(lst2), type(lst2))
#LST1 = LST2 donc leurs id sont egaux...


# Exo 3
# déclaration de la fonction ajouter_elt(lst=[0, 1, 2], elt=3)
def ajouter_elt(lst=[0,1,2], elt=3):
    lst.append(elt)
    print("lst:", id(lst))
    return lst
#print(ajouter_elt())
#1ere itération
#lst: 126486166846272
#2eme iteration
#lst: 126316772899648
#L'id donc change a chaque iteration pareil que dans l'exo 2
def add_char(ch = "abc", elt="d"):
    ch += elt
    return ch
####print(id(add_char()))
#Python est un langage qui attribut de maniere dynamique
# la memoire vive afin de stocker les données comme une variable
#, fonctions, ect ect et donc leurs emplacements (id ne cessent de se modifier
#) ce qui est visualisé ici par mes fonctions de votre tp.

import random
def exo4(vmin, vmax, vseuil):
    ## Fonction generer(nbr, vmin, vmax) pour générer un tableau de 'nbr'valeurs
    ## comprises entre 'vmin' et 'vmax'
    ## Fonction combienInferieur(table, vseuil) pour compter le nombre devaleurs
    ## d'un tableau 'table' inférieures à la valeur 'vseuil'
    nb = 100
    print(f"Générer {nb} nombres entiers entre 0 et 100")
    tab = generer(nb, 0, 100)
    tab.sort()
    print(tab)
    total = combienInferieur(tab, 25)
    print(f"Il y en a {total} inférieurs à 25")
def generer(nbr, vmin, vmax):
    lst = []
    for i in range(nbr):
        lst.append(random.randint(vmin, vmax))
    return lst
def combienInferieur(table, vseuil):
    total = 0
    for i in table:
        if i < vseuil:
            total += 1
    return total
def fct_userfinal():
    vmin = int(input("min:"))
    vmax = int(input("max:"))
    choice = str(input("Voulez-vous un seuil? (o/n)"))
    choice.lower()
    if choice == "o" or choice == "oui":
        vseuil = int(input("seuil: "))
    else:
        vseuil = 30
    print(exo4(vmin, vmax, vseuil))
#fct_userfinal()
def nettoyer(texte):
    texte = texte.lower()
    a_supprimer = " ,;:.!?'-()/_"
    a_desaccentuer = "àâäéèêëîïôöùûü"
    sansaccent = "aaaeeeeiioouuuc"
    for char in a_supprimer:
        texte = texte.replace(char, "")
    for char in range(len(a_desaccentuer)):
        texte = texte.replace(a_desaccentuer[char], sansaccent[char])
    print("txt propre", texte)
    return texte
def palindrome(texte="02/02/2020"):
    texte = nettoyer(texte)
    if texte == texte[::-1]:
        print("Palindrome")
    else:
        print("Pas Palindrome")
#palindrome(str(input("Pal:")))