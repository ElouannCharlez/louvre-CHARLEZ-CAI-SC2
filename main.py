import jeu,time
import utils


def titre():
    f = utils.charger_fichier("sauvegarde")
    print("Paris, 8 h 05. Une nuit froide de mars vient de s'achever. \nLe téléphone sonne : le directeur du musée du Louvre est au bout du fil.")
    print("\n« Détective "+ f["detective"]["nom"] +", il faut venir immédiatement ! Cette nuit, la Galerie d'Apollon a été dérobée. Quatre pièces majeures ont disparu »")

    print("\nListe des pièces disparues : ")
    time.sleep(4)
    for obj in utils.charger_fichier("objets_voles"):
        print("• "+obj["id"]+" — "+obj["nom"]+" — vitrine "+obj["vitrine"]+", "+obj["emplacement"]+" — "+str(obj["valeur_estimee"])+" €")
        time.sleep(0.5)
    print("\nValeur totale estimée : "+str(f["verite"]["vol_au_depart"])+" €")
    print("\nUn appel du musée vous confie la mission de résoudre l’affaire.")
    time.sleep(1)
    print("À vous de jouer, "+ f["detective"]["nom"] +" !\n")

def main():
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
    jeu.debuter_enquete(detective)

if __name__ == "__main__":
    main()