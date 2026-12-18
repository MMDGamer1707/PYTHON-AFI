MATRICULES = ["test1", "test2"]
FILIERES = ("GELO", "SRT", "DevWeb") #partie4
ETUDIANTS = [
        {"matricule": "test1", "nom": "etudiant_test", "prenom": "vide", "filiere": "GELO", "notes": {"Python":10, "Math": 12, "Anglais": 16 }},

        {"matricule": "test2", "nom": "D", "prenom": "M", "filiere": "SRT", "notes": {"Python":14, "Math": 15, "Anglais": 10 }},
        ] #partie5, affichage dans etudiants.py

#partie1
from etudiants import ajouter_etudiant, afficher_etudiants, rechercher_etudiant, enregistrer_note
from menu import afficher_menu, saisir_notes, generer_bultin
from notes import calculer_moyenne
from statistiques import statistiques_classe 


print("Filieres: ", len(FILIERES))
print(FILIERES)



choix = afficher_menu()
while choix != 7:

    print("Votre choix est: ",choix)

    #switch/match = beaucoup de if else if

    match choix:
        case 1:
            #ces trois intruction represent ajouter_etudiant
            etudiant = ajouter_etudiant(MATRICULES, FILIERES)
            MATRICULES.append(etudiant["matricule"])
            ETUDIANTS.append(etudiant)
        case 2:
            afficher_etudiants(ETUDIANTS)
        case 3:
            rechercher_etudiant(ETUDIANTS)
        case 4:
            note = saisir_notes()
            enregistrer_note(ETUDIANTS, note, calculer_moyenne) 
        case 5:
            etud = rechercher_etudiant(ETUDIANTS)
            generer_bultin(etud, calculer_moyenne(etud["notes"]))
        case 6:
            statistiques_classe(ETUDIANTS, calculer_moyenne)



    
    choix = afficher_menu()

