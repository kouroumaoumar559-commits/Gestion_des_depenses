# Module persistance.py
# Sauvegarde et chargement des donnees dans le fichier donnees.json
# Structure du fichier : {"utilisateur": {...}, "depenses": [...]}

import json

FICHIER = "donnees.json"


def lire_fichier(fichier):
    # retourne le contenu du fichier, ou des donnees vides s'il n'existe pas
    try:
        f = open(fichier, "r", encoding="utf-8")
        donnees = json.load(f)
        f.close()
        return donnees
    except FileNotFoundError:
        return {"utilisateur": {}, "depenses": []}
    except json.JSONDecodeError:
        print("Le fichier", fichier, "est abime, on recommence avec des donnees vides.")
        return {"utilisateur": {}, "depenses": []}


def ecrire_fichier(donnees, fichier):
    f = open(fichier, "w", encoding="utf-8")
    json.dump(donnees, f, indent=4, ensure_ascii=False)
    f.close()


def sauvegarder_utilisateur(utilisateur, fichier=FICHIER):
    donnees = lire_fichier(fichier)
    donnees["utilisateur"] = utilisateur
    ecrire_fichier(donnees, fichier)


def charger_utilisateur(fichier=FICHIER):
    return lire_fichier(fichier)["utilisateur"]


def sauvegarder_depenses(depenses, fichier=FICHIER):
    donnees = lire_fichier(fichier)
    donnees["depenses"] = depenses
    ecrire_fichier(donnees, fichier)


def charger_depenses(fichier=FICHIER):
    # appelee au demarrage du programme pour recharger les depenses
    return lire_fichier(fichier)["depenses"]
