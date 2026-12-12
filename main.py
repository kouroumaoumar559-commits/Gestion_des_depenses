# Programme principal - Gestion des depenses personnelles

import utilisateur
import depenses

profil = {}
liste = []

utilisateur.saisir_utilisateur(profil)
utilisateur.afficher_utilisateur(profil)

depenses.saisir_depense(liste)
depenses.saisir_depense(liste)
depenses.afficher_depenses(liste)
depenses.modifier_depense(liste)
depenses.supprimer_depense(liste)
depenses.menu_filtres(liste)
depenses.afficher_statistiques(liste)
