# Programme principal - Gestion des depenses personnelles

import utilisateur
import depenses
import persistance


def afficher_menu():
    print("\n===== Gestion des dépenses personnelles =====")
    print("1. Gérer le profil utilisateur")
    print("2. Ajouter une dépense")
    print("3. Modifier une dépense")
    print("4. Supprimer une dépense")
    print("5. Afficher toutes les dépenses")
    print("6. Rechercher une dépense")
    print("7. Filtrer les dépenses")
    print("8. Afficher les statistiques")
    print("9. Sauvegarder les données")
    print("0. Quitter")


def menu_profil(profil):
    print("\n1. Saisir le profil")
    print("2. Afficher le profil")
    print("3. Modifier le profil")
    choix = input("Votre choix : ")
    if choix == "1":
        utilisateur.saisir_utilisateur(profil)
    elif choix == "2":
        utilisateur.afficher_utilisateur(profil)
    elif choix == "3":
        utilisateur.modifier_utilisateur(profil)
    else:
        print("Choix invalide.")


def sauvegarder(profil, liste):
    persistance.sauvegarder_utilisateur(profil)
    persistance.sauvegarder_depenses(liste)


def main():
    # chargement automatique au demarrage
    profil = persistance.charger_utilisateur()
    liste = persistance.charger_depenses()

    if len(profil) == 0:
        print("Bienvenue ! Commencez par creer votre profil.")
        utilisateur.saisir_utilisateur(profil)
    else:
        print("Bonjour", profil["prenom"], "!")

    choix = ""
    while choix != "0":
        afficher_menu()
        choix = input("Votre choix : ")

        if choix == "1":
            menu_profil(profil)
        elif choix == "2":
            depenses.saisir_depense(liste)
        elif choix == "3":
            depenses.modifier_depense(liste)
        elif choix == "4":
            depenses.supprimer_depense(liste)
        elif choix == "5":
            depenses.afficher_depenses(liste)
        elif choix == "6":
            numero = depenses.demander_numero("Numero a rechercher : ")
            i = depenses.rechercher_depense(liste, numero)
            if i == -1:
                print("Depense introuvable.")
            else:
                depenses.afficher_depense(liste[i])
        elif choix == "7":
            depenses.menu_filtres(liste)
        elif choix == "8":
            depenses.afficher_statistiques(liste)
        elif choix == "9":
            sauvegarder(profil, liste)
            print("Donnees sauvegardees.")
        elif choix == "0":
            sauvegarder(profil, liste)
            print("Donnees sauvegardees. Au revoir !")
        else:
            print("Choix invalide, entrez un nombre entre 0 et 9.")


main()
