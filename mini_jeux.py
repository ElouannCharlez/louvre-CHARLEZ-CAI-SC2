import utils

def _charger_enigme(identifiant):
    enigmes=utils.charger_fichier("enigmes")
    dictionnaire={}
    for i in range (len(enigmes)):
        if identifiant == enigmes[i]["id"]:
            dictionnaire=enigmes[i]
        else:
            dictionnaire=None
    return dictionnaire

#if __name__=="__main__":
   # print(_charger_enigme("E02"))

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
    print(dict["indice"])
    compt=1
    tentative = input("Identifier le mot-clé:")
    while compt < 3 and tentative != dict["reponse"]:
        print("code refusé(", 3 - compt, "tentative(s) restante(s))")
        print(dict["indice"])
        detective["score"] -= 2
        tentative = input("Identifier à nouveau le mot-clé :")
        compt += 1
    if tentative == dict["reponse"]:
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

    verite=utils.charger_fichier("verite_partie")
    for i in range (len(dict)):
        if verite["type_affaire"] == dict["versions"][i]["type"]:
            dictionnaire=dict["versions"][i]
            compt1=i

    if verite["type_affaire"] == None:
        return False
    compt = 1
    tentative = input("sélectionner une réponse :")
    while tentative != "A" and tentative != "B" and tentative != "C" :
        tentative = input("sélectionner une réponse :")
    while compt < 3 and tentative != dictionnaire["bonne_reponse"]:
        detective["score"] -= 3
        tentative = input("sélectionner à nouveau une réponse :")
        compt += 1

    if tentative == dict["reponse"]:
        detective["score"] += 10
        return True
    else:
        print(dict["reponse"])
        return False

if __name__ == "__main__":
    detective = {"nom": "Warne",
                 "chapitre": 3,
                 "score": 35,
                 "suspects_identifies": ["V02", "V05"],
                 "indices_trouves": ["I01", "I03", "I04"]}
    verite = {
        "coupable_principal": "V04",
        "complice": "E02",
        "type_affaire": "voleur_complice",
        "innocente": None,
        "vol_au_depart": 20600000,
        "scores_de_base": {"V01": 18, "V02": 7, "V03": 25, "V04": 12,
                           "V05": 21, "V06": 9, "V07": 28, "E01": 15,
                           "E02": 23, "E03": 8, "E04": 19, "E05": 11
                           }}
    print(incoherence(detective,verite))

