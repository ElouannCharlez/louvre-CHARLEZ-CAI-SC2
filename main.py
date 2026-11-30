def titre():








def main():
    nom_saisi=input("Entrer votre nom: ")
    while nom_saisi !="":
        nom_saisi = input("Entrer votre nom: ")
    detective = {
        "nom": nom_saisi,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": []
    }
    print(titre())
    titre.time.sleep(30)
    print("Le nom du détective est",nom_saisi)