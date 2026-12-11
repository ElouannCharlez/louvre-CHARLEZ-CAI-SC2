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
    indice = utils.charger_fichier("indices")
    visiteur = utils.charger_fichier("visiteurs")
    for fichier in indice:
        if role=="contournement_alarme" or role=="temoignage_contradictoire ":
            if verite["complice"]=="null":
                implique.append(verite["coupable_principal"])
            else :
                implique.append(verite["couplice"])
        elif role=="empreinte_gants" or role=="chronologie_trou":
            implique.append(verite["couplice"])
        elif role=="extrait_camera":
            implique.append(verite["couplice"])
        elif role=="mise_en_scene":
            implique.append(verite["visiteur_piégé"])
        elif role=="alibi_solide":
            innocent.append()
        elif role=="faux_vol":
            for i in range(len(verite)):
                innocent.append(verite[i]["nom"])
        else:
            innocent=[]
            implique=[]

    return implique,innocent

if __name__ == "__main__":
    verite=utils.charger_fichier("verite_partie")
    print(_cibles("contournement_alarme",verite))



