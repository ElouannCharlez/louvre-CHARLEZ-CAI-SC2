import utils

def _charger_enigme(identifiant):
    enigmes=utils.charger_fichier("enigmes")
    for i in range (len(enigmes)):
        if identifiant == enigmes[i]["id"]:
            return enigmes[i]
    return None

# if __name__=="__main__":
#    print(_charger_enigme("E02"))

def _normaliser(texte):
    str=""
    texte1=texte.strip()
    VARIANTES = {
        "a": "àáâãäåāăąǎǟǡǻȁȃȧḁạảấầẩẫậắằẳẵặⱥ",
        "b": "ƀɓḃḅḇ",
        "c": "çćĉċčƈȼḉ",
        "d": "ďđɗḋḍḏḑḓð",
        "e": "èéêëēĕėęěȅȇȩɇḕḗḙḛḝẹẻẽếềểễệ",
        "f": "ƒḟ",
        "g": "ĝğġģǥǧǵɠḡ",
        "h": "ĥħȟḣḥḧḩḫẖⱨ",
        "i": "ìíîïĩīĭįİıǐȉȋɨḭḯỉị",
        "j": "ĵǰɉ",
        "k": "ķƙǩḱḳḵⱪ",
        "l": "ĺļľŀłƚḷḹḻḽⱡ",
        "m": "ḿṁṃɱ",
        "n": "ñńņňŉƞǹɲṅṇṉṋ",
        "o": "òóôõöøōŏőơǒǫǭǿȍȏȫȭȯȱṍṏṑṓọỏốồổỗộớờởỡợ",
        "p": "ƥṕṗᵽ",
        "q": "ɋʠ",
        "r": "ŕŗřȑȓɍṙṛṝṟɽ",
        "s": "śŝşšșṡṣṥṧṩȿſ",
        "t": "ţťŧƫƭțṫṭṯṱẗⱦ",
        "u": "ùúûüũūŭůűųưǔǖǘǚǜȕȗṳṵṷṹṻụủứừửữự",
        "v": "ṽṿʋ",
        "w": "ŵẁẃẅẇẉẘ",
        "x": "ẋẍ",
        "y": "ýÿŷƴȳɏẏẙỳỵỷỹ",
        "z": "źżžƶȥẑẓẕɀⱬ",
    }
    for k,v in VARIANTES.items():
        for car in v:
            texte1=texte1.replace(car,k)

    for i in range(len(texte1)):
        str=str+texte1[i]
    texte_minuscule=texte1.lower()
    return texte_minuscule

#if __name__ == "__main__":
    #(_normaliser("ééçàeàée"))

import utils

def enigme_logique(detective):
    dict=_charger_enigme("E01")
    print(dict["titre"])
    print(dict["question"])
    compt=1
    tentative=input("Saisir un code à trois chiffres :")
    while compt<3 and tentative != dict["reponse"]:
        print("code refusé(",3-compt,"tentative(s) restante(s))")
        print(dict["indice"])
        tentative = input("Saisir à nouveau un code à trois chiffres :")
        print(dict["indice"])
        compt += 1
    if tentative == dict["reponse"]:
        detective["score"]+=10
        return True
    else:
        detective["score"]-=10
        return False

#if __name__ == "__main__":
    #detective = {"nom": "Warne",
                 #"chapitre": 3,
                 #"score": 35,
                 #"suspects_identifies": ["V02", "V05"],
                 #"indices_trouves": ["I01", "I03", "I04"]}
    #print(enigme_logique(detective))

def mots_cles(detective) :
    dict = _charger_enigme("E02")
    print(dict["titre"])
    print(dict["texte"])
    compt=1
    tentative = input("Identifier le mot-clé:")
    while compt < 3 and _normaliser(tentative.lower()) != _normaliser(dict["reponse"]):
        print("code refusé(", 3 - compt, "tentative(s) restante(s))")
        print(dict["indice"])
        detective["score"] -= 2
        tentative = input("Identifier à nouveau le mot-clé :")
        compt += 1
    if _normaliser(tentative.lower()) == _normaliser(dict["reponse"]):
        detective["score"] += 10
        return True
    else:
        print(dict["reponse"])
        return False

#if __name__ == "__main__":
    #detective = {"nom": "Warne",
                # "chapitre": 3,
                # "score": 35,
                 #"suspects_identifies": ["V02", "V05"],
                 #"indices_trouves": ["I01", "I03", "I04"]}
    #print(mots_cles(detective))

def incoherence(detective, verite):
    dict = _charger_enigme("E03")
    dictionnaire={}
    for i in range (len(dict["versions"])):
        if verite["type_affaire"] == dict["versions"][i]["type"]:
            dictionnaire=dict["versions"][i]

    if verite["type_affaire"] == None or verite["type_affaire"] == "":
        return False
    else:
        print(dictionnaire["choix"])
        compt = 1
        tentative = input("sélectionner une réponse :")
        while tentative != "A" and tentative != "B" and tentative != "C" :
            tentative = input("sélectionner une réponse :")
        while compt < 3 and tentative != dictionnaire["bonne_reponse"]:
            detective["score"] -= 3
            print(dictionnaire["choix"])
            print("incohérence non identifiée(", 3 - compt, "tentative(s) restante(s))")
            tentative = input("sélectionner à nouveau une réponse :")
            compt += 1

        if tentative == dictionnaire["bonne_reponse"]:
            detective["score"] += 10
            return True
        else:
            print("la bonne réponse est",dictionnaire["bonne_reponse"])
            return False

#if __name__ == "__main__":
    #detective = {"nom": "Warne",
                 #"chapitre": 3,
                 #"score": 35,
                 #"suspects_identifies": ["V02", "V05"],
                 #"indices_trouves": ["I01", "I03", "I04"]}
    #verite = {
        #"coupable_principal": "V04",
        #"complice": "E02",
       # "type_affaire":"mise_en_scene",
       # "complice":"E04",
       # "innocent":"E06",
        #"vol_au_depart": 20600000,
        #"scores_de_base": {"V01": 18, "V02": 7, "V03": 25, "V04": 12,
                          # "V05": 21, "V06": 9, "V07": 28, "E01": 15,
                          # "E02": 23, "E03": 8, "E04": 19, "E05": 11
                         # "" }}
    #print(incoherence(detective,verite))
import random

def horaires(detective):
    dict =_charger_enigme("E04")
    dict_aleatoire=[]
    dict_correct=[]
    dict_heure=[]
    str=""
    for i in range (len(dict["evenements"])):
        dict_aleatoire.append(dict["evenements"][i]["lettre"])
        dict_heure.append(dict["evenements"][i]["heure"])
        dict_correct.append(dict["evenements"][i]["lettre"])
    random.shuffle(dict_aleatoire)
    for i in range (len(dict_aleatoire)):
        print("lettre={},evenement={}".format(dict_aleatoire[i],dict["evenements"][i]["evenement"]))
    for i in range(len(dict_correct)):
        str += dict_correct[i]
    print("Six événements ont été extraits des journaux techniques.")
    tentative=input("Remettez-les dans l'ordre chronologique en tapant leurs lettres:")
    compt=1
    tentative="".join(tentative.split())
    tentative=tentative.lower()
    while compt < 3 and str != tentative:
        detective["score"] -= 3
        tentative = input("Saisir un autre ordre chronologique :")
        tentative = "".join(tentative.split())
        tentative = tentative.lower()
        compt += 1
    if tentative == str:
        detective["score"] += 10
        for i in range(len(dict_correct)):
            print("heure={},evenement={}".format(dict_heure[i],dict["evenements"][i]["evenement"]))
        return True
    else:
        for i in range(len(dict_correct)):
            print("heure={},evenement={}".format(dict_heure[i],dict["evenements"][i]["evenement"]))
        return False


#if __name__=="__main__":
   # detective = {"nom": "Warne",
   # "chapitre": 3,
    #"score": 35,
    #"suspects_identifies": ["V02", "V05"],
    #"indices_trouves": ["I01", "I03", "I04"]
               #  }
    #print(horaires(detective))




