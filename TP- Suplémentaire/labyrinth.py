import sys, random, time
from PyQt5.QtWidgets import QApplication, QGraphicsScene, QGraphicsView
from PyQt5.QtGui import QColor, QPen, QBrush
from PyQt5.QtCore import QTimer, QRect, Qt
# Définition des constantes
DIM_LABY = 3
DIM_FENETRE = 600
DIM_CASE = (DIM_FENETRE) // DIM_LABY
NORD, EST, SUD, OUEST = 1, 2, 3, 4
# Fonctions.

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