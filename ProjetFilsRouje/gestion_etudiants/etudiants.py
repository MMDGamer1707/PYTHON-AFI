def ajouter_etudiant(matricules, filieres):
    print("Creation d'etudiant")
    matricule = input("Entrer la matricule: ")
    while matricule in matricules:
        matricule = input("La matricule entrer etait fausse, entrer une nouvelle: ")
    
    prenom = input("Entrer le prenom: ")
    nom = input("Entrer le nom: ")

    age = int(input("Entrer l'age: "))
    while age<16:
        age = int(input("L'age devrait etre superieur a 16,\nEntrer l'age: "))
    
    filiere = input("Entrer la filiere: ")
    while filiere not in filieres:
        print(filieres)
        filiere = input("La filiere n'existe pas, choisir entre : ")
    return {"matricule":matricule, "nom":nom, "prenom": prenom, "age":age, "filiere":filiere, "notes":{"Python":"", "Math":"","Anglais":""}}



def afficher_etudiants(liste):
    print("Nombre d'etudiants: ",len(liste))
    for e in liste:
        print("Index: ",liste.index(e),", Etudiant: ",e)


def rechercher_etudiant(etudiants):
    e = {}
    matricule = input("Entre la matricule de l'etudiant: ")
    for e in etudiants:
        if e["matricule"] == matricule:
            print("\n###Etudiant trouvee###")
            print(e)
            print("######################")
            return e
        else:
            print("\n###Cet etudiant n'existe pas###")


def enregistrer_note(etudiants, note, calculer_moyenne):
    matricule = input("Entre la matricule de l'etudiant: ")
    for e in etudiants:
        if e["matricule"] == matricule:
            e["notes"] = note
            print("###Etudiant trouvee et notes enregistree avec succe###")
            print("La moyenne est de: ",calculer_moyenne(note))
            return "succes"

    print("Cette matricule n'a pas etait trouver")




