import json, time

def chemin(nom):
    return "data/"+nom+".json"

# if __name__ == "__main__":
#     print(chemin("visiteurs"))
#     print(chemin("enigmes"))

def charger_fichier(nom):
    with open(chemin(nom),"r",encoding='utf-8') as f:
        return json.load(f)

# if __name__ == "__main__":
#     print(charger_fichier("visiteurs"))
#     print(charger_fichier("enigmes"))

def ecrire_json(donnees, nom):
    with open(chemin(nom), "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=4)

# if __name__ == "__main__":
#     ecrire_json([{"code": "E01", "nom": "Indiana Jones", "role": "chef de la sécurité"},{"code": "E02", "nom": "Tintin", "role": "garde de nuit"},{"code": "E03", "nom": "Lara Croft", "role": "conservatrice"},{"code": "E04", "nom": "Sherlock Holmes", "role": "responsable des réserves"},{"code": "E05", "nom": "Phileas Fogg", "role": "régisseur des salles"}],"test")

def noter_au_journal(message):
    with open("data/journal_enquete.txt", "a",encoding='utf-8') as f:
        f.write(time.strftime("%d/%m/%Y %H:%M:%S")+" : "+message+"\n\n")

# if __name__ == "__main__":
#     noter_au_journal("visiteurs")
#     noter_au_journal("enigmes")

def remplacer_rapport(contenu):
    with open("data/rapport_final.txt", "w",encoding='utf-8') as f:
        f.write(contenu)

# if __name__ == "__main__":
#     remplacer_rapport("Le coupable semble etre Elouann")
#     remplacer_rapport("L'arme a été retrouvé chez Johan !")

def trier(scores):
    tab=[]
    for cle in scores:
        if tab==[]:
            tab=[(cle,scores[cle])]
        else:
            i=0
            while i<len(tab) and tab[i][1]>scores[cle]:
                i+=1
            tab=tab[:i]+[(cle,scores[cle])]+tab[i:]
    return tab

# if __name__ == "__main__":
#     print(trier({"alan":15,"elou":18,"oscar":9,"johan":16 }))
#     print(trier({}))
#     print(trier({"alan": -5, "elou": 88, "oscar": -2, "johan": 0}))