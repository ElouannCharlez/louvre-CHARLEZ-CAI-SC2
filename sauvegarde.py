import utils
import os


def verifier():
    tab=utils.charger_fichier("sauvegarde")
    chemin ="data/sauvegarde.json"
    compt1=0
    if os.path.exists(chemin):
        compt=1
    else:
        compt=0
    if compt==1 and tab!="":
        for cle in ("detective","contexte","verite"):
            if tab[cle]!= None and tab[cle] != "":
                compt1+=1
            else:
                compt1+=0
    else:
        return False

    if compt1==3:
        return True
    else:
        return False

#if __name__ == "__main__":
    print(verifier())

def charger():
    tab=utils.charger_fichier("sauvegarde")
    tuple = ()
    for cle in ("detective","contexte","verite"):
        tuple +=(tab[cle],)
    return tuple

#if __name__ == "__main__":
    print(charger())
    tab = utils.charger_fichier("sauvegarde")
    print(tab["sauvegarde_le"])

import time
import json

def sauvegarder(detective, contexte, verite):
    sauvegarde=utils.charger_fichier("sauvegarde")
    sauvegarde["detective"]=detective
    sauvegarde["contexte"]=contexte
    sauvegarde["verite"]=verite
    sauvegarde["sauvegarde_le"]=time.strftime(("%d/%m/%Y %H:%M:%S"))
    utils.ecrire_json(sauvegarde, "sauvegarde")

# if __name__ == "__main__":
#     sauvegarder("detective", "contexte", "verite")

def effacer():
    donnees = {"detective": None, "contexte": None, "verite": None, "sauvegarde_le": None}
    utils.ecrire_json(donnees, "sauvegarde")
    # sauvegarde=utils.charger_fichier("sauvegarde")
    # for cle in sauvegarde.keys():
    #     sauvegarde[cle]="null"
    # return sauvegarde

#if __name__ == "__main__":
    # print(effacer())




