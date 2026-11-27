import sys, random, time, PyQt5
from PyQt5.QtWidgets import QApplication, QGraphicsScene, QGraphicsView
from PyQt5.QtGui import QColor, QPen, QBrush
from PyQt5.QtCore import QTimer, QRect, Qt

# Définition des constantes
DIM_LABY = 3
DIM_FENETRE = 600
DIM_CASE = (DIM_FENETRE) // DIM_LABY
NORD, EST, SUD, OUEST = 1, 2, 3, 4

# Fonctions.
def initialise_laby():
    tab_laby = []
    for lig in range(DIM_LABY):
        ligne_laby = initialise_ligne(lig)
        tab_laby.append(ligne_laby)
    return tab_laby


def initialise_ligne(lig):
    ligne_laby = []
    for col in range(DIM_LABY):
        case = initialise_case(lig, col)
        ligne_laby.append(case)
    return ligne_laby

def initialise_case(lig, col):
    coul = QColor(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
    numero = col + lig * DIM_LABY
    return [numero, True, True, True, True, coul]
    
# Fonction principale pour initialiser et lancer le programme.
nb_agglomerations = 0
app = QApplication(sys.argv)

# Vue et scène graphique
view = QGraphicsView()
scene = QGraphicsScene()
view.setScene(scene)
view.setWindowTitle("Labyrinthe")
view.setGeometry(100, 100, DIM_FENETRE + 4, DIM_FENETRE + 4)
scene.setBackgroundBrush(QBrush(QColor(200, 200, 200)))
view.show()

# Initialisation du labyrinthe
initialise_laby()
print(laby)

#dessine_laby(scene, laby)
sys.exit(app.exec_())