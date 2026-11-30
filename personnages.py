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

if __name__=="__main__":
    visiteurs=_lire_personnages("visiteurs")
    employes=_lire_personnages("employes")
    code={}
    for i in range(len(visiteurs)):
        code[visiteurs[i][0]]=visiteurs[i][1]
    for i in range(len(employes)):
        code[employes[i][0]]=employes[i][1]
    print(code)





