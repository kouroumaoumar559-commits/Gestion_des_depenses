# Module utilisateur.py
# Gestion du profil de l'utilisateur (stocke dans un dictionnaire)


def saisir_utilisateur(utilisateur):
    print("\n--- Saisie du profil ---")
    prenom = input("Prenom : ")
    while prenom == "":
        print("Le prenom ne peut pas etre vide.")
        prenom = input("Prenom : ")

    nom = input("Nom : ")
    while nom == "":
        print("Le nom ne peut pas etre vide.")
        nom = input("Nom : ")

    age = input("Age : ")
    while not age.isdigit():
        print("L'age doit etre un nombre.")
        age = input("Age : ")

    courriel = input("Courriel : ")
    while "@" not in courriel:
        print("Le courriel doit contenir un @.")
        courriel = input("Courriel : ")

    utilisateur["prenom"] = prenom
    utilisateur["nom"] = nom
    utilisateur["age"] = int(age)
    utilisateur["courriel"] = courriel
    print("Profil enregistre.")


def afficher_utilisateur(utilisateur):
    if len(utilisateur) == 0:
        print("Aucun profil.")
    else:
        print("\n--- Profil ---")
        print("Prenom :", utilisateur["prenom"])
        print("Nom :", utilisateur["nom"])
        print("Age :", utilisateur["age"])
        print("Courriel :", utilisateur["courriel"])


def modifier_utilisateur(utilisateur):
    if len(utilisateur) == 0:
        print("Aucun profil a modifier, il faut d'abord le creer.")
        saisir_utilisateur(utilisateur)
        return

    print("Laissez vide pour garder l'ancienne valeur.")
    prenom = input("Nouveau prenom : ")
    if prenom != "":
        utilisateur["prenom"] = prenom

    nom = input("Nouveau nom : ")
    if nom != "":
        utilisateur["nom"] = nom

    age = input("Nouvel age : ")
    if age.isdigit():
        utilisateur["age"] = int(age)

    courriel = input("Nouveau courriel : ")
    if "@" in courriel:
        utilisateur["courriel"] = courriel

    print("Profil modifie.")
