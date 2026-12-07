import random,utils,sauvegarde

def entrer():
    print("APPUYER SUR ENTREE")#rajouter txt ambiance
    a = input()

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
        verite["innocente"] = random.choice(utils.charger_fichier("visiteurs"))["code"]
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


