MATRICULES = ["test1", "test2"]
FILIERES = ("GELO", "SRT", "DevWeb") #partie4
ETUDIANTS = [
        {"matricule": "test1", "nom": "etudiant_test", "prenom": "vide", "filiere": "GELO", "notes": {"Python":10, "Math": 12, "Anglais": 16 }},

        {"matricule": "test2", "nom": "D", "prenom": "M", "filiere": "SRT", "notes": {"Python":14, "Math": 15, "Anglais": 10 }},
        ] #partie5, affichage dans etudiants.py

#partie1
from etudiants import getInfo, afficher, rechercher, enregistrer_note
from menu import menu, saisir_notes, generer_bultin
from notes import moyenne


print("Filieres: ", len(FILIERES))
print(FILIERES)



choix = menu()
while choix != 7:

    print("Votre choix est: ",choix)

    #switch/match = beaucoup de if else if

    match choix:
        case 1:
            #ces trois intruction represent ajouter_etudiant
            etudiant = getInfo(MATRICULES, FILIERES)
            MATRICULES.append(etudiant["matricule"])
            ETUDIANTS.append(etudiant)
        case 2:
            afficher(ETUDIANTS)
        case 3:
            rechercher(ETUDIANTS)
        case 4:
            note = saisir_notes()
            enregistrer_note(ETUDIANTS, note)
            print("La moyenne est de: ",moyenne(note))
        case 5:
            etud = rechercher(ETUDIANTS)
            generer_bultin(etud, moyenne(etud["notes"]))


    
    choix = menu()

