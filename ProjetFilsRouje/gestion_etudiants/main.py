MATRICULES = []
FILIERES = ("GELO", "SRT", "DevWeb") #partie4
ETUDIANTS = [] #partie5, affichage dans etudiants.py

#partie1
from etudiants import getInfo, afficher
from menu import menu

print("Filieres: ", len(FILIERES))
print(FILIERES)



choix = menu()
while choix != 7:

    print("Votre choix est: ",choix)

    #switch/match = beaucoup de if else if

    match choix:
        case 1:
            etudiant = getInfo(MATRICULES, FILIERES)
            MATRICULES.append(etudiant["matricule"])
            ETUDIANTS.append(etudiant)
        case 2:
            afficher(ETUDIANTS)

    
    choix = menu()

