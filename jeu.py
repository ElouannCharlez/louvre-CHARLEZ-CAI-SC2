import random,utils,sauvegarde,indices,time,mini_jeux,personnages

def entrer():
    input("Appuyez sur Entrée pour continuer… ")

# if __name__ == "__main__":
#     print(entrer())

def _generer_partie():
    verite = {}
    verite["type_affaire"] = random.choice(["voleur_unique", "voleur_complice", "mise_en_scene", "faux_vol"])
    if verite["type_affaire"] == "faux_vol":
        verite["coupable_principal"] = None
    else:
        verite["coupable_principal"] = random.choice(utils.charger_fichier("visiteurs"))["code"]

    if verite["type_affaire"] == "voleur_complice":
        verite["complice"] = random.choice(utils.charger_fichier("employes"))["code"]
    else:
        verite["complice"] = None

    if verite["type_affaire"] == "mise_en_scene":
        a = random.choice(utils.charger_fichier("visiteurs"))["code"]
        while a==verite["coupable_principal"]:
            a = random.choice(utils.charger_fichier("visiteurs"))["code"]
        verite["innocente"] = a
    else:
        verite["innocente"] = None

    verite["vol_au_depart"]=0
    for obj in utils.charger_fichier("objets_voles"):
        verite["vol_au_depart"]+=obj["valeur_estimee"]

    verite["scores_de_base"] = {}
    for visit in utils.charger_fichier("visiteurs"):
        verite["scores_de_base"][visit["code"]] = 0
    for emplo in utils.charger_fichier("employes"):
        verite["scores_de_base"][emplo["code"]] = 0
    utils.ecrire_json(verite,"verite_partie")
    return verite

# if __name__=="__main__":
#     _generer_partie()

def _afficher_etat(detective, verite):
    print("\n\n--- État de l'enquête — Chapitre ",detective["chapitre"]," ---")
    print("Score du détective : ", detective["score"])
    print("Suspects identifiés (" + str(len(detective["suspects_identifies"])) + "/7) : ", end="")
    visiteurs = utils.charger_fichier("visiteurs")
    for sus in detective["suspects_identifies"][:-1]:
        print(visiteurs[int(sus[-1])-1]["nom"],end=", ")           ### sus est sous la forme V0n avec n le numero du visiteur+1 donc on récupère juste celui-ci
    if len(detective["suspects_identifies"])!=0:
        print(visiteurs[int(detective["suspects_identifies"][-1][-1])-1]["nom"])
    else:
        print("Aucun")
    print("Indices trouvés ("+ str(len(detective["indices_trouves"])) + "/7) : ",end="")
    for ind in detective["indices_trouves"][:-1]:
        print(ind,end=", ")
    if len(detective["indices_trouves"])!=0:
        print(detective["indices_trouves"][-1])
    else:
        print("Aucun")
    sauvegarde.sauvegarder(detective, "Chapitre "+str(detective["chapitre"]), verite)
    print("\n")

# if __name__ == "__main__":
#     detective = {"nom": "Warne",
#         "chapitre": 3,
#         "score": 35,
#         "suspects_identifies": ["V02", "V05"],
#         "indices_trouves": ["I01", "I03", "I04"]}
#     _afficher_etat(detective, 0)

def _relever_indice(detective, code, verite):
    f = utils.charger_fichier("indices")
    for ind in f:
        if ind["id"] == code:
            if code not in detective["indices_trouves"] and code in indices.choisir_indices(verite["type_affaire"]):
                detective["indices_trouves"].append(code)

# if __name__ == "__main__":
#     detective = {"nom": "Warne",
#         "chapitre": 2,
#         "score": 0,
#         "suspects_identifies": [],
#         "indices_trouves": []}
#     verite={"type_affaire": "faux_vol"}
#     _relever_indice(detective, "I01", verite)
#     print(detective)

def _chapitre1(detective, contexte, verite):
    print("="*40)
    print("CHAPITRE 1 : DECOUVERTE DU VOL")
    print("=" * 40,"\n")

def _chapitre2(detective, contexte, verite):
    print("=" * 40)
    print("CHAPITRE 2 : INSPECTION DE LA SCÈNE")
    print("=" * 40, "\n")
    print("La scène est bouclée, rubalises déployées. Vous examinez les vitrines :")
    print("les serrures V12, V14, V16 et V18 présentent des micro-rayures récentes !")
    time.sleep(3)

    print("[+ Indice I01 ajouté à votre dossier]")
    time.sleep(1)
    _relever_indice(detective, "I01", verite)

    indices.afficher_cartes(detective,verite)
    print("Le directeur vous confie les accès : « Ouvrez la salle des caméras pour consulter les enregistrements de la nuit. »")
    time.sleep(5)

    print("\n--- ÉNIGME LOGIQUE ---")
    if mini_jeux.enigme_logique(detective):
        print("\nBien vu ! Le voyant passe au vert.\n")
    else:
        print("\nDommage... Mais pas de soucis : vous arrivez à forcer la porte !\n")
    print("La salle des caméras est ouverte. Les images sont copiées ; leur analyse ")
    print("demandera quelques heures (elle sera disponible au chapitre 4).\n")
    time.sleep(3)
    entrer()
    utils.noter_au_journal("Chapitre 2 terminé : salle des caméras ouverte, les images pourront être analysés dans le chapitre 4")
    detective["chapitre"]=3

# if __name__ == "__main__":
#     detective = {"nom": "Warne",
#         "chapitre": 2,
#         "score": 0,
#         "suspects_identifies": [],
#         "indices_trouves": []}
#     contexte={}
#     verite={
#     "type_affaire": "faux_vol"
#     }
#     _chapitre2(detective, contexte, verite)
#     print(detective)

def _chapitre3(detective, contexte, verite):
    print("="*40)
    print("CHAPITRE 3 : INTERROGATOIRES")
    print("=" * 40,"\n")
    liste_pers = personnages.lire_personnage(detective, contexte, verite)
    print("Sept visiteurs étaient présents au musée durant la nuit : ")
    for tupl in personnages.visiteurs:
        print(tupl[0],"-",tupl[1],"("+tupl[2]+")")
    print("\nCinq employés étaient de service :")
    for tupl in personnages.employes:
        print(tupl[0], "-", tupl[1], "(" + tupl[2] + ")")
    print("\nInterrogez les personnes une à une. Tapez un code (V01 à V07, E01 à E05),'aide' pour rappeler la liste, ou 'suite' pour passer au chapitre suivant.")
    code = input("\nCode : ")
    while code.lower()!="suite":
        time.sleep(3)
        if code.lower()=="aide":
            print("\n   Visiteurs : V01 à V07. Employés : E01 à E05.")
        elif code.upper()>="V01" and code.upper()<="V07":
            print("\n\nVous interrogez", personnages.visiteurs[int(code[2])-1][1],",", personnages.visiteurs[int(code[2])-1][2], "(présent(e) hier soir).")
            print(personnages.visiteurs[int(code[2])-1][1], "déclare : \n« ",end="")
            if verite["coupable_principal"]==personnages.visiteurs[int(code[2])-1][1]:
                coupable="coupable"
            else:
                coupable="innocent"
            f = utils.charger_fichier("temoignages.json")
            for phrase in f[int(code[2])-1][coupable]:
                print(phrase)
            time.sleep(3)
            if coupable=="coupable":
                print("(Micro-attitude : le témoin évite le regard, il cherche ses mots.)")
            else:
                print("(Micro-attitude : le témoin est calme et répond avec précision.)")
            if code not in contexte["interroge"]:
                contexte["interroge"].append(code)
        elif code.upper()>="E01" and code.upper()<="E05":
            print("\n\nVous interrogez", personnages.employes[int(code[2])-1][1],",", personnages.employes[int(code[2])-1][2], "(présent(e) hier soir).")
            print(personnages.employes[int(code[2])-1][1], "déclare : \n« ",end="")
            if verite["coupable_principal"]==personnages.employes[int(code[2])-1][1]:
                coupable="coupable"
            else:
                coupable="innocent"
            f = utils.charger_fichier("temoignages.json")
            for phrase in f[int(code[2])+6][coupable]:
                print(phrase)
            time.sleep(3)
            if coupable=="coupable":
                print("(Micro-attitude : le témoin évite le regard, il cherche ses mots.)")
            else:
                print("(Micro-attitude : le témoin est calme et répond avec précision.)")
            if code not in contexte["interroge"]:
                contexte["interroge"].append(code)
        else:
            print("\nCe code n'existe pas ! Vous pouvez toujours appuyer sur aide pour voir les personnages à interroger ou sur suite pour passer à la suite ")
        code = input("\nCode : ")
    print("Avant de quitter le musée, un gardien vous remet le registre de nuit retrouvé sur une clé USB dans le bureau de la sécurité.\n [+ Indice I03 ajouté à votre dossier]")
    time.sleep(5)
    _relever_indice(detective, "I03", verite)
    print("\n\n--- RECHERCHE DE MOTS-CLÉS ---")
    if mini_jeux.mots_cles(detective):
        print("\nExact. Ce détail confirme plusieurs présences.")
        print(" [+ Indice I04 ajouté à votre dossier]")
        time.sleep(3)
        _relever_indice(detective, "I04", verite)
    else:
        print("\nMalgré vos efforts,  le registre reste inexploitable")
    if "I05" in indices.choisir_indices(verite["type_affaire"]):
        print(" [+ Indice I05 ajouté à votre dossier]")
        time.sleep(3)
        _relever_indice(detective, "I05", verite)
    detective["chapitre"]=4

if __name__ == "__main__":
    detective = {"nom": "Warne",
        "chapitre": 2,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": ["I01","I02"]}
    contexte={}
    verite={
    "type_affaire": "faux_vol",
    "coupable_principal": "V04",
    "complice": None
    }
    _chapitre3(detective, contexte, verite)
    print(detective)
    print(contexte)


