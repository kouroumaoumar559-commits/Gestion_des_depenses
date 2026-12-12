# Quelques tests des fonctions du projet
# Execution : python tests.py

import os
import depenses
import persistance

liste = []
depenses.ajouter_depense(liste, 45.5, "Transport", "2026-12-01", "Essence")
depenses.ajouter_depense(liste, 120.0, "Alimentation", "2026-12-02", "Epicerie")
depenses.ajouter_depense(liste, 15.25, "Loisirs", "2026-11-20", "Cinema")
depenses.ajouter_depense(liste, 30.0, "Alimentation", "2026-12-05", "Restaurant")

# Test 1 : ajout et numeros
print("Test 1 :", len(liste) == 4 and liste[3]["numero"] == 4)

# Test 2 : recherche
print("Test 2 :", depenses.rechercher_depense(liste, 3) == 2
      and depenses.rechercher_depense(liste, 99) == -1)

# Test 3 : validation des dates
print("Test 3 :", depenses.date_valide("2026-12-01")
      and not depenses.date_valide("2026-13-01")
      and not depenses.date_valide("01-12-2026"))

# Test 4 : filtres
print("Test 4 :", len(depenses.filtrer_par_periode(liste, "2026-12-01", "2026-12-31")) == 3
      and len(depenses.filtrer_par_categorie(liste, "alimentation")) == 2
      and len(depenses.filtrer_par_montant(liste, 20, 50)) == 2)

# Test 5 : total
print("Test 5 :", depenses.montant_total(liste) == 210.75)

# Test 5b : moyenne, plus grande depense, total par categorie
print("Test 5b :", round(depenses.depense_moyenne(liste), 2) == 52.69
      and depenses.depense_plus_elevee(liste)["numero"] == 2
      and depenses.total_par_categorie(liste)["Alimentation"] == 150.0
      and depenses.depense_plus_elevee([]) is None)

# Test 6 : sauvegarde puis chargement
profil = {"prenom": "Nadine", "nom": "Nadou", "age": 20, "courriel": "nadine@email.com"}
persistance.sauvegarder_utilisateur(profil, "test.json")
persistance.sauvegarder_depenses(liste, "test.json")
print("Test 6 :", persistance.charger_utilisateur("test.json") == profil
      and persistance.charger_depenses("test.json") == liste)
os.remove("test.json")

# Test 7 : fichier absent
print("Test 7 :", persistance.charger_utilisateur("inexistant.json") == {}
      and persistance.charger_depenses("inexistant.json") == [])

# Test 8 : fichier JSON abime
f = open("abime.json", "w")
f.write("{ pas du json")
f.close()
print("Test 8 :", persistance.charger_depenses("abime.json") == [])
os.remove("abime.json")

# Statistiques affichees pour verifier a l'oeil
depenses.afficher_statistiques(liste)
