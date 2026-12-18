def afficher_menu():
    print("")
    print("==============================")
    print("   GESTION ETUDIANTS")
    print("1: Ajouter un etudiants")
    print("2: Afficher les etudiants")
    print("3: Rechercher un etudiant")
    print("4: Enregistrer les notes et voir la moyenne")
    print("5: Afficher le bulletin d'un etudiant")
    print("6: Afficher les statistiques")
    print("7: Quitter")
    while True:
        choix = int(input("Votre choix: "))
        if choix in range(1,8): #note: dernier chiffre exclu
            return choix
        else:
            print("ERREUR: CHOIX INVALIDE")


def saisir_notes():
    
    note = {"Python": 0, "Math": 0, "Anglais": 0}
    print("==============================")
    print("    ENREGISTREMENT DE NOTES")
    note["Python"] = int(input("Entrer la note de Python: "))
    note["Math"] = int(input("Entrer la note de Math: "))
    note["Anglais"] = int(input("Entrer la note d'Anglais: "))
    #il y aura une erreur si l'utulisateur n'rntre pas de nombre, a coriger

    return note

def generer_bultin(etudiant, moyenne):
    print("=====================================")
    print("        BULTIN DE NOTES")
    print("=====================================")
    
    print("\n\nMatricule: ", etudiant["matricule"],"\nNom: ", etudiant["nom"],"\nprenom: ", etudiant["nom"])

    print("Matiere               Notes")
    print("---------------------------")
    print("Python                   ", etudiant["notes"]["Python"])
    print("Mathematique             ", etudiant["notes"]["Math"])
    print("Anglais                  ", etudiant["notes"]["Anglais"])
    print("--------------------------")
    print("Moyenne generale      ", moyenne) #Il faut arrondir la moyenne
    
    decision = ""

    if moyenne > 10:
        decision = "ADMIS"
    else:
        decision = "RETENU"
        



