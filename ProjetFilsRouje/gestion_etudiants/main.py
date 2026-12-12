#CONSTANTES
MATRICULES = []
FILIERES = ("GELO", "SRT")

#partie1
from etudiants import getInfo
from menu import menu

choix = menu()
print("Votre choix est: ",choix)

#switch/match = beaucoup de if else if

match choix:
    case 1:
        etudiant = getInfo(MATRICULES, FILIERES)
        MATRICULES.append(etudiant["matricule"])

for i in MATRICULES:
    print(i)
