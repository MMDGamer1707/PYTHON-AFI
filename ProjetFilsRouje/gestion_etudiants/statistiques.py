def statistiques_classe(etudiants, calculer_moyenne):
    etud_evalue = []
    for e in etudiants:
        if e["notes"] == {"Python": "", "Math": "", "Anglais": ""}:
            #Notes non enregistrer = passer
            pass
        else:
            etud_evalue.append(e)

    etud_admi = []
    for e in etud_evalue:
        if calculer_moyenne(e["notes"]) > 10:
            etud_admi.append(e)

    notes_classes = []
    for e in etud_evalue:
        notes_classes.append(round(calculer_moyenne(e["notes"]), 2))
    
    total_note = 0
    for n in notes_classes:
        total_note = total_note + n
    
    etud_sup_15 = []
    for e in etud_evalue:
        if calculer_moyenne(e["notes"]) >= 15:
            etud_sup_15.append(e)
    
    print("=========================================")
    print("     STATISTIQUES DE LA CLASSE")
    print("=========================================")
    print("\nNombre d'etudiants: ", len(etudiants),"\nEtudiants elvalue: ", len(etud_evalue), "\nEtudiants admis: ", len(etud_admi), "\nEtudiants ajourne: ", len(etudiants) - len(etud_admi))
    print("\n\nMoyenne de la classe: ", round(total_note/len(etud_evalue), 2), "\nMeilleur note: ", max(notes_classes), "\nPlus faible note: ", min(notes_classes))
    print("\n\nEtudiants ayant une note >= 15: ")
    if len(etud_sup_15) == 0:
        print("Auccune")
    for e in etud_sup_15:
        print("\n-", e["nom"]," ", e["prenom"], " : ", calculer_moyenne(e["notes"]))
    print("\n\n=========================================")
