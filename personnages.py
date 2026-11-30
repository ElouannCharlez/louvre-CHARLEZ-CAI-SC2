import utils

def _lire_personnages(nom):
    tab= utils.charger_fichier(nom)
    tuple=()
    for i in range(len(tab)):
        bis=()
        for cle in tab[i]:
            bis=bis+(tab[i][cle],)
        tuple=tuple+(bis,)
    return tuple


visiteurs=_lire_personnages("visiteurs")
employes=_lire_personnages("employes")
code={}
nbr=visiteurs+(employes,)
for i in range(len(nbr)):
    code[nbr[i][0]]=nbr[i][1]


