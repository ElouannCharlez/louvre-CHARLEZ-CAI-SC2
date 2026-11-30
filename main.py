def titre():
    import time
    print("Paris, une nuit de mars. Quatre bijoux majeurs disparaissent de la Galerie d'Apollon du Louvre : ")
    print("• le Collier de la Reine")
    print("• le Diadème impérial")
    print("• la Broche des Bourbon")
    print("• le Bracelet de l'Impératrice")
    print("Un appel du musée vous confie la mission de résoudre l’affaire.")
    time.sleep(1)
    print("À vous de jouer, Détective ! Entrez votre nom pour commencer l’enquête. ")

def main():
    import time
    titre()
    time.sleep(1)
    nom_saisi=input("Quel est votre nom?")
    while nom_saisi =="":
        nom_saisi = input("Quel est votre nom? ")
    detective = {
        "nom": nom_saisi,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": []
    }
    print("Le nom du détective est",nom_saisi,".")