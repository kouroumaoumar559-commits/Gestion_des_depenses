# Gestion des depenses personnelles

Projet du cours BIN1000. Programme en Python qui permet de gerer ses depenses :
ajouter, modifier, supprimer, afficher, rechercher, filtrer et voir des statistiques.
Les donnees sont sauvegardees dans le fichier `donnees.json`.

## Lancer le programme

    python main.py

## Fichiers

- `main.py` : menu principal
- `utilisateur.py` : profil de l'utilisateur (dictionnaire)
- `depenses.py` : gestion des depenses (liste de dictionnaires)
- `persistance.py` : sauvegarde et lecture du profil et des dépenses (JSON)
- `tests.py` : tests automatiques des 3 modules (`python tests.py`, chaque test doit afficher True)
- `donnees_exemple.json` : exemple de fichier de donnees

## Scenarios de tests manuels (menu)

Profil (etape 1) :
1. Premier lancement sans donnees.json : le programme demande le profil.
2. Laisser le prenom vide, entrer "abc" comme age, un courriel sans @ : un message d'erreur s'affiche et la question est reposee.
3. Menu 1 puis 2 : le profil s'affiche.
4. Menu 1 puis 3 : changer seulement l'age (Entree pour les autres) : seul l'age change.

Depenses (etape 2) :
1. Ajouter 3 depenses (essayer un montant "abc" et une date "2026-14-01" : refuses).
2. Afficher les depenses (option 5), rechercher le numero 2 puis le numero 99 (option 6).
3. Modifier le montant de la depense 1 (option 3), supprimer la depense 2 (option 4), supprimer le numero 99.
4. Filtrer par periode, categorie et montant (option 7), afficher les statistiques (option 8).

Persistance (etape 4) :
1. Ajouter des depenses, choisir 9 puis 0.
2. Relancer `python main.py` : le programme dit bonjour avec le prenom et l'option 5 affiche les memes depenses.
