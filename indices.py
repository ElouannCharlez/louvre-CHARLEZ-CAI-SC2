def choisir_indices(type_affaire):
    liste=[]
    if type_affaire=="faux_vol":
        liste=["I01","I07","I09","I10"]
    elif type_affaire=="mise_en_scene":
        liste=["I08"]
    else:
        liste.append("I08")
    return liste

#if __name__=="__main__":
    type_affaire="faux_vol"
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
        if type_affaire=="mise_en_scene":
            implique.append(verite["visiteur_piégé"])
        else:
            implique.append(verite["complice"])
    elif role=="mise_en_scene":
        implique.append(verite["visiteur_piégé"])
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
    personnages=verite["score_de_base"]
    for indice in range (len(indices)):
        for personnage in personnages.keys():
            if personnage in indices[indice][1][0]:
                personnages[personnage]+=15
                if personnages[personnage]>100:
                    personnages[personnage]=100
            elif personnage in indices[indice][1][1]:
                personnages[personnage]-=20
                if personnages[personnage]<0:
                    personnages[personnage]=0
    return personnages

def afficher_cartes(detective,verite):
    indices = utils.charger_fichier("indices")
    for i in indices:
        if i["id"] in detective["indices_trouves"] and i["id"] in choisir_indices(detective["type_affaire"]):
            print(i["id"])
            print(i["texte"])







