import random,utils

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



