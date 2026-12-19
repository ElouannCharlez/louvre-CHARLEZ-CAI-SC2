import personnages,utils,time,random

def trouver_personne(code):
    for tupl in personnages.visiteurs:
        if tupl[0] == code:
            return ("visiteur",tupl[1],tupl[2])
    for tupl in personnages.employes:
        if tupl[0] == code:
            return ("employe",tupl[1],tupl[2])
    return (None,None,None)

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