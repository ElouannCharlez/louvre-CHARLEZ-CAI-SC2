def choisir_indices(type_affaire):
    liste=[]
    if type_affaire=="faux_vol":
        liste=["101","107","109","110"]
    elif type_affaire=="mise_en_scene":
        liste=["108"]
    else:
        liste.append("108")
    return liste

#if __name__=="__main__":
    type_affaire="faux_vol"
    print(choisir_indices(type_affaire))

def _cibles(role,verite):
    l1=[]
    l2=[]
    if role=="contournement_alarme" or role=="temoignage_contradictoire ":

    elif role=="empreinte_gants" or role=="chronologie_trou":

    elif role=="extrait_camera":

    elif role=="mise_en_scene":

    elif role=="alibi_solide":

    elif role=="faux_vol":

    else:

