# Module depenses.py
# Les depenses sont dans une liste de dictionnaires, par exemple :
# {"numero": 1, "montant": 45.5, "categorie": "Transport",
#  "date": "2026-12-01", "description": "Essence"}


def saisir_montant(message):
    montant = -1
    while montant <= 0:
        texte = input(message)
        try:
            montant = float(texte)
        except ValueError:
            montant = -1
        if montant <= 0:
            print("Le montant doit etre un nombre positif.")
    return montant


def date_valide(date):
    # format attendu : AAAA-MM-JJ
    if len(date) != 10 or date[4] != "-" or date[7] != "-":
        return False
    annee = date[0:4]
    mois = date[5:7]
    jour = date[8:10]
    if not (annee.isdigit() and mois.isdigit() and jour.isdigit()):
        return False
    if int(mois) < 1 or int(mois) > 12:
        return False
    if int(jour) < 1 or int(jour) > 31:
        return False
    return True


def saisir_date(message):
    date = input(message)
    while not date_valide(date):
        print("La date doit etre au format AAAA-MM-JJ.")
        date = input(message)
    return date


def prochain_numero(depenses):
    numero = 0
    for d in depenses:
        if d["numero"] > numero:
            numero = d["numero"]
    return numero + 1


def ajouter_depense(depenses, montant, categorie, date, description):
    depense = {}
    depense["numero"] = prochain_numero(depenses)
    depense["montant"] = montant
    depense["categorie"] = categorie
    depense["date"] = date
    depense["description"] = description
    depenses.append(depense)
    return depense


def saisir_depense(depenses):
    print("\n--- Ajouter une depense ---")
    montant = saisir_montant("Montant : ")
    categorie = input("Categorie : ")
    date = saisir_date("Date (AAAA-MM-JJ) : ")
    description = input("Description : ")
    d = ajouter_depense(depenses, montant, categorie, date, description)
    print("Depense numero", d["numero"], "ajoutee.")


def afficher_depense(d):
    print(d["numero"], "-", d["date"], "-", d["categorie"], "-",
          d["montant"], "$ -", d["description"])


def afficher_depenses(depenses):
    if len(depenses) == 0:
        print("Aucune depense.")
    else:
        print("\nNumero - Date - Categorie - Montant - Description")
        for d in depenses:
            afficher_depense(d)


def rechercher_depense(depenses, numero):
    # retourne la position de la depense dans la liste, ou -1
    for i in range(len(depenses)):
        if depenses[i]["numero"] == numero:
            return i
    return -1


def demander_numero(message):
    texte = input(message)
    while not texte.isdigit():
        print("Il faut entrer un nombre.")
        texte = input(message)
    return int(texte)


def supprimer_depense(depenses):
    numero = demander_numero("Numero de la depense a supprimer : ")
    i = rechercher_depense(depenses, numero)
    if i == -1:
        print("Cette depense n'existe pas.")
    else:
        depenses.pop(i)
        print("Depense supprimee.")


def modifier_depense(depenses):
    numero = demander_numero("Numero de la depense a modifier : ")
    i = rechercher_depense(depenses, numero)
    if i == -1:
        print("Cette depense n'existe pas.")
        return
    d = depenses[i]
    afficher_depense(d)
    print("Laissez vide pour garder l'ancienne valeur.")

    montant = input("Nouveau montant : ")
    if montant != "":
        try:
            if float(montant) > 0:
                d["montant"] = float(montant)
        except ValueError:
            print("Montant invalide, il n'est pas modifie.")

    categorie = input("Nouvelle categorie : ")
    if categorie != "":
        d["categorie"] = categorie

    date = input("Nouvelle date : ")
    if date != "":
        if date_valide(date):
            d["date"] = date
        else:
            print("Date invalide, elle n'est pas modifiee.")

    description = input("Nouvelle description : ")
    if description != "":
        d["description"] = description

    print("Depense modifiee.")


def filtrer_par_periode(depenses, debut, fin):
    resultat = []
    for d in depenses:
        if d["date"] >= debut and d["date"] <= fin:
            resultat.append(d)
    return resultat


def filtrer_par_categorie(depenses, categorie):
    resultat = []
    for d in depenses:
        if d["categorie"].lower() == categorie.lower():
            resultat.append(d)
    return resultat


def filtrer_par_montant(depenses, minimum, maximum):
    resultat = []
    for d in depenses:
        if d["montant"] >= minimum and d["montant"] <= maximum:
            resultat.append(d)
    return resultat


def menu_filtres(depenses):
    print("\n1. Filtrer par periode")
    print("2. Filtrer par categorie")
    print("3. Filtrer par montant")
    choix = input("Votre choix : ")
    if choix == "1":
        debut = saisir_date("Date de debut : ")
        fin = saisir_date("Date de fin : ")
        afficher_depenses(filtrer_par_periode(depenses, debut, fin))
    elif choix == "2":
        categorie = input("Categorie : ")
        afficher_depenses(filtrer_par_categorie(depenses, categorie))
    elif choix == "3":
        minimum = saisir_montant("Montant minimum : ")
        maximum = saisir_montant("Montant maximum : ")
        afficher_depenses(filtrer_par_montant(depenses, minimum, maximum))
    else:
        print("Choix invalide.")


def montant_total(depenses):
    total = 0
    for d in depenses:
        total = total + d["montant"]
    return total


def depense_moyenne(depenses):
    if len(depenses) == 0:
        return 0
    return montant_total(depenses) / len(depenses)


def depense_plus_elevee(depenses):
    if len(depenses) == 0:
        return None
    plus_grande = depenses[0]
    for d in depenses:
        if d["montant"] > plus_grande["montant"]:
            plus_grande = d
    return plus_grande


def total_par_categorie(depenses):
    totaux = {}
    for d in depenses:
        if d["categorie"] in totaux:
            totaux[d["categorie"]] += d["montant"]
        else:
            totaux[d["categorie"]] = d["montant"]
    return totaux


def afficher_statistiques(depenses):
    if len(depenses) == 0:
        print("Aucune depense.")
        return
    print("\n--- Statistiques ---")
    print("Nombre de depenses :", len(depenses))
    print("Total :", round(montant_total(depenses), 2), "$")
    print("Moyenne :", round(depense_moyenne(depenses), 2), "$")
    print("Plus grande depense :")
    afficher_depense(depense_plus_elevee(depenses))
    print("Total par categorie :")
    totaux = total_par_categorie(depenses)
    for categorie in totaux:
        print(" ", categorie, ":", round(totaux[categorie], 2), "$")
