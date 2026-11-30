import utils
def verifier():
    utils.charger_fichier("sauvegarde")
    if "detective" != "nulle" and "contexte"!="nulle" and "verite"!="nulle":
        return True
    else:
        return False

#if __name__ == "__main__":
    print(verifier())

def charger():
