import personnages,utils,time,random

def trouver_personne(code):
    for tupl in personnages.visiteurs:
        if tupl[0] == code:
            return ("visiteur",tupl[1],tupl[2])
    for tupl in personnages.employes:
        if tupl[0] == code:
            return ("employe",tupl[1],tupl[2])
    return (None,None,None)

# if __name__ == "__main__":
#     print(trouver_personne("V01"))
#     print(trouver_personne("E02"))
#     print(trouver_personne("E07"))

def interroger(detective, code, verite, contexte):
    tupl = trouver_personne(code)
    print(tupl)
    if tupl[0]=="visiteur":
        print("\n\nVous interrogez", tupl[1], ",",
              tupl[2], "(présent(e) hier soir).")
        print(tupl[1], "déclare : \n« ", end="")
        if verite["coupable_principal"] == code:
            coupable = "coupable"
            if random.randint(1,10)<=3:
                coupable = "innocent"
        else:
            coupable = "innocent"
            if random.randint(1,10)<=3:
                coupable = "coupable"
        f = utils.charger_fichier("temoignages")
        for i in range(len(f[int(code[2]) - 1][coupable])):
            print(f[int(code[2]) - 1][coupable][i], end="")
            if i + 1 == len(f[int(code[2]) - 1][coupable]):
                print(" »")
            else:
                print()
        time.sleep(3)
        if coupable == "coupable":
            print("(Micro-attitude : le témoin évite votre regard, il cherche ses mots.)")
        else:
            print("(Micro-attitude : le témoin est calme et répond avec précision.)")
        if code not in contexte["interroges"]:
            contexte["interroges"].append(code)
            detective["score"]+=5
            detective["suspects_identifies"].append(code)

    elif tupl[0]=="employe":
        print("\n\nVous interrogez", tupl[1], ",",
              tupl[2], "(présent(e) hier soir).")
        print(tupl[1], "déclare : \n« ", end="")
        if verite["coupable_principal"] == code:
            coupable = "coupable"
            if random.randint(1, 10) <= 3:
                coupable = "innocent"
        else:
            coupable = "innocent"
            if random.randint(1, 10) <= 3:
                coupable = "coupable"
        f = utils.charger_fichier("temoignages")
        for i in range(len(f[int(code[2]) + 6][coupable])):
            print(f[int(code[2]) + 6][coupable][i], end="")
            if i + 1 == len(f[int(code[2]) + 6][coupable]):
                print(" »")
            else:
                print()
        time.sleep(3)
        if coupable == "coupable":
            print("(Micro-attitude : le témoin évite votre regard, il cherche ses mots.)")
        else:
            print("(Micro-attitude : le témoin est calme et répond avec précision.)")
        if code not in contexte["interroges"]:
            contexte["interroges"].append(code)
            detective["score"] += 5

# if __name__ == "__main__":
#     detective = {"nom": "Warne",
#         "chapitre": 2,
#         "score": 0,
#         "suspects_identifies": [],
#         "indices_trouves": []}
#     contexte={"interroges":[]}
#     verite={
#     "type_affaire": "voleur_unique",
#     "coupable_principal": "V04",
#     "complice": None,
#     "innocente": None,
#     "vol_au_depart": 20600000,
#     "scores_de_base": {
#         "V01": 13,
#         "V02": 22,
#         "V03": 20,
#         "V04": 14,
#         "V05": 11,
#         "V06": 25,
#         "V07": 16,
#         "E01": 8,
#         "E02": 5,
#         "E03": 14,
#         "E04": 1,
#         "E05": 23
#         }
#     }
#     code="V01"
#     interroger(detective, code, verite, contexte)
#     print(detective, contexte, verite)