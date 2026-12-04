import utils

def _charger_enigme(identifiant):
    enigmes=utils.charger_fichier("enigmes")
    dictionnaire={}
    for i in range (len(enigmes)):
        print(enigmes[i])
        if identifiant == enigmes[i]["id"]:
            dictionnaire=enigmes[i]
    return dictionnaire

#if __name__=="__main__":
    print(_charger_enigme("E02"))

