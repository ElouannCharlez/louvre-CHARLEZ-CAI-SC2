import random,utils,sauvegarde,indices,time,mini_jeux,personnages,main

import enquete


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
        verite["scores_de_base"][visit["code"]] = random.randint(0,25)
    for emplo in utils.charger_fichier("employes"):
        verite["scores_de_base"][emplo["code"]] = random.randint(0,25)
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
    main.titre()
    print("Vous gagnez la Galerie d'Apollon : quatre vitrines vides, un sas d'alarme neutralisé, et un personnel sous le choc. L'enquête commence. ")
    detective["chapitre"]=2
    entrer()


def _chapitre2(detective, contexte, verite):
    print("\n"+"=" * 40)
    print("CHAPITRE 2 : INSPECTION DE LA SCÈNE")
    print("=" * 40, "\n")
    print("La scène est bouclée, rubalises déployées. Vous examinez les vitrines :")
    print("les serrures V12, V14, V16 et V18 présentent des micro-rayures récentes !")
    time.sleep(3)

    print("[+ Indice I01 ajouté à votre dossier]\n")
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
    print("Sept visiteurs étaient présents au musée durant la nuit : ")
    for tupl in personnages.visiteurs:
        print(tupl[0],"-",tupl[1],"("+tupl[2]+")")
    time.sleep(3)
    print("\nCinq employés étaient de service :")
    for tupl in personnages.employes:
        print(tupl[0], "-", tupl[1], "(" + tupl[2] + ")")
    time.sleep(3)
    print("\nInterrogez les personnes une à une. Tapez un code (V01 à V07, E01 à E05),'aide' pour rappeler la liste, ou 'suite' pour passer au chapitre suivant.")
    time.sleep(3)
    code = input("\nCode : ")
    while code.lower().strip()!="suite":
        code = code.upper().strip()
        if code=="AIDE":
            print("\n   Visiteurs : V01 à V07. Employés : E01 à E05.")
        elif enquete.trouver_personne(code)!=(None,None,None):
            enquete.interroger(detective, code, verite, contexte)
        else:
            print("\nCe code n'existe pas ! Vous pouvez toujours appuyer sur aide pour voir les personnages à interroger ou sur suite pour passer à la suite ")
        time.sleep(2)
        code = input("\nCode : ")
    print("Avant de quitter le musée, un gardien vous remet le registre de nuit retrouvé sur une clé USB dans le bureau de la sécurité.\n [+ Indice I03 ajouté à votre dossier]")
    time.sleep(3)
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
        print("En recoupant les déclarations, vous repérez une contradiction nette.")
        print(" [+ Indice I05 ajouté à votre dossier]")
        time.sleep(3)
        _relever_indice(detective, "I05", verite)
    detective["chapitre"]=4
    utils.noter_au_journal("Chapitre 3 terminé : "+ "La réserve a joué un rôle clé dans le vol, "*("I04" in detective["indices_trouves"]) +"certains alibis se contredisent, "*("I04" in detective["indices_trouves"])+"bien joué enquêteur !")
    entrer()

def _chapitre4(detective,contexte,verite):
    print("=" * 40)
    print("CHAPITRE 4 : ANALYSE DES INDICES ")
    print("=" * 40, "\n")
    _relever_indice(detective, "I02", verite)
    if "I02" in detective["indices_trouves"]:
        print("[+ Indice I02 ajouté à votre dossier]")
    _relever_indice(detective, "I06", verite)
    if "I06" in detective["indices_trouves"]:
        print("[+ Indice I06 ajouté à votre dossier]")
    _relever_indice(detective, "I08", verite)
    if "I08" in detective["indices_trouves"]:
        print("[+ Indice I08 ajouté à votre dossier]")
    indices.afficher_cartes(detective,verite)
    time.sleep(3)
    print("\nUn détail vous chiffonne dans le dossier. Examinez les incohérences.")
    print("\n--- DÉTECTION D'INCOHÉRENCES ---")
    time.sleep(1)
    if mini_jeux.incoherence(detective,verite):
        print("Incohérence identifiée : vous savez désormais interpréter ces éléments.")
    else:
        print("Soudainement, toutes les informations sont lucides : vous savez désormais interpréter ces éléments.")
    time.sleep(2)
    print("\nVous confrontez chaque indice aux emplois du temps : les scores de suspicion évoluent. ")
    scores = utils.trier(indices.analyser(detective,verite))
    for couple in scores:
        if couple[0]>="E01" and couple[0]<="E05":
            couple[0]=personnages.employes[couple[0][-1]-1]
        else:
            couple[0]=personnages.visiteurs[couple[0][-1]-1]
        cpt=1
        while (couple[1]/(10**cpt))%10>=10:
            cpt+=1
        espaces = 30-cpt-len(couple[0])
        print(" - "+str(couple[0])+(" "*espaces)+str(couple[1]))
    detective["chapitre"]=5
    utils.noter_au_journal(detective["hypotheses"])
    entrer()

# if __name__ == "__main__":
#     detective = {"nom": "Warne",
#         "chapitre": 2,
#         "score": 0,
#         "suspects_identifies": [],
#         "indices_trouves": ["I01","I02"]}
#     contexte={"interroges": ["V01", "V03", "E02"]}
#     verite={
#     "type_affaire": "faux_vol",
#     "coupable_principal": "V04",
#     "complice": None
#     }
#     _chapitre3(detective, contexte, verite)
#     print(detective)
#     print(contexte)

def debuter_enquete(detective):
    recup = False
    if sauvegarde.verifier():
        sauve = sauvegarde.charger()
        print("\n\nSAUVEGARDE :", sauve,end="\n\n")
        rep = input("Souhaitez-vous reprendre votre sauvegarde ? ( OUI/NON )")
        while rep.lower().strip() != "oui" and rep.lower().strip() != "non":
            print("\n\nSAUVEGARDE :", sauve, end="\n\n")
            rep = input("Souhaitez-vous reprendre votre sauvegarde ? ( OUI/NON )")
        if rep.upper().strip() == "OUI":
            detective = sauve[0]
            contexte = sauve[1]
            verite = sauve[2]
            recup = True
    if not recup:
        contexte = {"interroges":[]}
        verite = _generer_partie()
    while detective["chapitre"]<=3:
        if detective["chapitre"]==1:
            sauvegarde.sauvegarder(detective, contexte, verite)   ### Je sauvegarde aussi avant car comme ça dans titre je peux utiliser les données de la sauvegarde où il y aura notamment le nom du détective
            _chapitre1(detective, contexte, verite)
            sauvegarde.sauvegarder(detective, contexte, verite)
        elif detective["chapitre"]==2:
            _chapitre2(detective, contexte, verite)
            sauvegarde.sauvegarder(detective, contexte, verite)
        elif detective["chapitre"]==3:
            _chapitre3(detective, contexte, verite)
            sauvegarde.sauvegarder(detective, contexte, verite)
    sauvegarde.effacer()
