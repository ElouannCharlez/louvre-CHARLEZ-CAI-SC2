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
    indice = utils.charger_fichier("indices")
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
            implique.append(verite["innocent"])
        else:
            implique.append(verite["complice"])
    elif role=="mise_en_scene":
        implique.append(verite["innocent"])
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

def analyser(detective, verite):
    indices = utils.charger_fichier("indices")
    scores=verite["score_de_base"]
    for indice in range (len(indices)):
        for personnage in scores.keys():
            if personnage in indices[indice][1][0]:
                scores[personnage]+=15
                if scores[personnage]>100:
                    scores[personnage]=100
            elif personnage in indices[indice][1][1]:
                scores[personnage]-=20
                if scores[personnage]<0:
                    scores[personnage]=0
    return scores

def afficher_cartes(detective,verite):
    indices = utils.charger_fichier("indices")
    for i in indices:
        if i["id"] in detective["indices_trouves"] and i["id"] in choisir_indices(verite["type_affaire"]):
            print(i["id"])
            print(i["texte"])

#if __name__=="__main__":
    #detective = {
        #"nom": "Warne",
        #"chapitre": 4,
        #"score": 25,
        #"suspects_identifies": ["V01", "V03", "V05"],
        #"indices_trouves": ["I01", "I03", "I04", "I05"]
    #}
#    verite = {
        #"coupable_principal": "V04",
        #"complice": "E02",
        #"type_affaire": "voleur_complice",
        #"innocente": None,
        #"vol_au_depart": 20600000,
        #: {"V01": 18, "V02": 7, "V03": 25, "V04": 12,
                           #"V05": 21, "V06": 9, "V07": 28, "E01": 15,
                           #"E02": 23, "E03": 8, "E04": 19, "E05": 11
                           #}}
    #print(afficher_cartes(detective,verite))

def  afficher_scores(scores):
    tab=[]
    for cle in scores.keys():
        tab.append(cle)
    n = len(tab)
    for i in range(n):
        indice_max = i
        for j in range(i + 1, n):
            if tab[j] > tab[indice_max]:
                indice_max = j
        tab[i], tab[indice_max] = tab[indice_max], tab[i]
    for i in tab:
        print(scores[i])

if __name__=="__main__":
    scores=analyser(detective, verite):








