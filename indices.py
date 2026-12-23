def choisir_indices(type_affaire):
    if type_affaire=="faux_vol":
        liste=["I01","I07","I09","I10"]
    elif type_affaire=="mise_en_scene":
        liste=["I01","I02","I03","I04","I05","I06","I08"]
    else:
        liste=["I01","I02","I03","I04","I05","I06"]
    return liste

#if __name__=="__main__":
    type_affaire="mise_en_scene"
    print(choisir_indices(type_affaire))
import utils

def _cibles(role,verite):
    implique = []
    innocent = []
    liste_visiteur=[]
    visiteur = utils.charger_fichier("visiteurs")
    for i in range (len(visiteur)):
        liste_visiteur.append(visiteur[i]["nom"])

    if role=="contournement_alarme" or role=="temoignage_contradictoire ":
        if verite["complice"]=="null":
            implique.append(verite["coupable_principal"])
        else :
            implique.append(verite["complice"])
    elif role=="empreinte_gants" or role=="chronologie_trou":
        implique.append(verite["complice"])
    elif role=="extrait_camera":
        if verite["type_affaire"]=="mise_en_scene":
            implique.append(verite["innocente"])
        else:
            implique.append(verite["complice"])
    elif role=="mise_en_scene":
        implique.append(verite["innocente"])
    elif role=="alibi_solide":
        for i in range(len(liste_visiteur)):
            if liste_visiteur[i]!=verite["coupable_principal"] or liste_visiteur[i]!=verite["visiteur_piégé"]:
                innocent.append(liste_visiteur[i])
    elif role=="faux_vol":
        innocent=liste_visiteur
    else:
        innocent=[]
        implique=[]

    return implique,innocent

#if __name__ == "__main__":
    verite=utils.charger_fichier("verite_partie")
    print(_cibles("alibi_solide",verite))

def cartes_trouvees(detective, verite):
    indices_trouves=[]
    indices=utils.charger_fichier("indices")
    for indice in indices:
        if indice["id"] in detective["indice_trouvés"]:
            indices_trouves.append({indice["id"]:_cibles(indice["role"],verite)})
    return indices_trouves

import personnages

def analyser(detective, verite):
    scores=verite["scores_de_base"]
    implique,innocent=_cibles(role,verite)
    visiteurs=personnages._lire_personnages("visiteurs")
    employes=personnages._lire_personnages("employes")
    for i in range (len(visiteurs)):
        personnage=visiteurs[i][0]
        if visiteurs[i][1] in implique:
            scores[personnage]+=15
            if scores[personnage]>100:
                scores[personnage]=100
        if visiteurs[i][1] in innocent:
            scores[personnage]-=20
            if scores[personnage]<0:
                scores[personnage]=0
    for j in range (len(employes)):
        personnage1 = employes[j][0]
        if employes[j][1] in implique:
            scores[personnage1]+=15
            if scores[personnage1]>100:
                scores[personnage1]=100
        if employes[j][1] in innocent:
            scores[personnage1]-=20
            if scores[personnage1]<0:
                scores[personnage1]=0

    detective["hypotheses"] = []
    for personnage in scores.keys():
        if scores[personnage]>=70:
            detective["hypotheses"].append(str(personnage) +" "+"est très suspect et qu’il faut concentrer les recherches sur lui")
        elif scores[personnage]<70 and scores[personnage]>=45:
            detective["hypotheses"].append(str(personnage) +" "+"est suspect et qu’il doit être interrogé en priorité ")
        elif scores[personnage]<=10:
            detective["hypotheses"].append(str(personnage)+" "+"est quasiment innocenté")
        else:
            detective["hypotheses"].append(None)

    return scores

#if __name__ == "__main__":
    verite=utils.charger_fichier("verite_partie")
    role="alibi_solide"
    implique, innocent = _cibles(role, verite)
    detective = {
        "nom": "Warne",
        "chapitre": 4,
        "score": 25,
        "suspects_identifies": ["V01", "V03", "V05"],
        "indices_trouves": ["I01", "I03", "I04", "I05"]
         }
    #verite = {
        #"coupable_principal": "V04",
        #"complice": "E02",
        #"type_affaire": "voleur_complice",
        #"innocente": None,
        #"vol_au_depart": 20600000,
        #"scores_de_base": {"V01": 18, "V02": 7, "V03": 25, "V04": 12,
                           #"V05": 21, "V06": 9, "V07": 28, "E01": 15,
                           #"E02": 23, "E03": 8, "E04": 19, "E05": 11
                           #}}
    print(analyser(detective,verite))
    print(detective)





def afficher_cartes(detective,verite):
    indices = utils.charger_fichier("indices")
    for i in indices:
        if i["id"] in detective["indices_trouves"] and i["id"] in choisir_indices(verite["type_affaire"]):
            print(i["titre"])
            print(i["texte"])

#if __name__=="__main__":
#    detective = {
#         "nom": "Warne",
#         "chapitre": 4,
#         "score": 25,
#         "suspects_identifies": ["V01", "V03", "V05"],
#         "indices_trouves": ["I01", "I03", "I04", "I05"]
#     }
#    verite = {
#         "coupable_principal": "V04",
#         "complice": "E02",
#         "type_affaire": "voleur_complice",
#         "innocente": None,
#         "vol_au_depart": 20600000,
#         "scores_de_base": {"V01": 18, "V02": 7, "V03": 25, "V04": 12,
#                            "V05": 21, "V06": 9, "V07": 28, "E01": 15,
#                            "E02": 23, "E03": 8, "E04": 19, "E05": 11
#                            }}
#    print(afficher_cartes(detective,verite))

def  afficher_scores(scores):
    tab=[]
    tab1=[]
    for cle in scores.keys():
        tab.append(scores[cle])
        tab1.append(cle)
    n = len(tab)
    for i in range(n):
        indice_max = i
        for j in range(i + 1, n):
            if tab[j] > tab[indice_max]:
                indice_max = j
        tab[i], tab[indice_max] = tab[indice_max], tab[i]
        tab1[i], tab1[indice_max] = tab1[indice_max], tab1[i]
    for i in range(len(tab)):
        print("score={},personnage={}".format(tab[i],tab1[i]))

#if __name__=="__main__":
    #role="mise_en_scene"
    #detective = {
        #"nom": "Warne",
        #"chapitre": 4,
        #"score": 25,
        #"suspects_identifies": ["V01", "V03", "V05"],
        #"indices_trouves": ["I01", "I03", "I04", "I05"]
    #}
    #verite = {
       # "coupable_principal": "V04",
        #"complice": "E02",
        #"type_affaire": "voleur_complice",
        #"innocente": None,
        #"vol_au_depart": 20600000,
        #"scores_de_base": {"V01": 18, "V02": 7, "V03": 25, "V04": 12,
                           #"V05": 21, "V06": 9, "V07": 28, "E01": 15,
                           #"E02": 23, "E03": 8, "E04": 19, "E05": 11
                          # }}
    #scores = analyser(detective, verite)
    #print(afficher_scores(scores))








