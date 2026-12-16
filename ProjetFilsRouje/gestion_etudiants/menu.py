def menu():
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





