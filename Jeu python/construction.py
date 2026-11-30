from inventaire import Inventaire

class Construction:
    def __init__(self, inventaire=None):
        self.constructions = { 
            "Lingot de fer": {"Fer": 5, "Charbon": 3},
            "Lingot d'acier": {"Lingot de fer": 2, "Charbon": 5},
            "Maille": {"Lingot de fer": 2},
            "Cuir": {"Herbes": 5, "Viande": 1},
            "Planche en bois": {"Bois": 6},
            "Bâton": {"Bois": 3},}
        self.inventaire = inventaire if inventaire is not None else Inventaire()

    def construire(self):
        print("Voici les objets que vous pouvez construire :")
        for item in self.constructions:
            message = f"Pour construire un(e) {item} ({self.inventaire.objets.get(item, 0)} possédé(s)), vous avez besoin de : "
            for ressource, quantité in self.constructions[item].items():
                ressources_requises = f"{quantité} {ressource} ({self.inventaire.objets.get(ressource, 0)} / {quantité} possédés)"
                message += f"{ressources_requises}, "
            message = message.rstrip(", ")

            print(message)
        choix = input("Quel objet voulez-vous construire ? ").strip()
        if choix in self.constructions:
            can_construct = True
            quantité_voulue = int(input(f"Combien de {choix} voulez-vous construire ? ").strip())
            for ressource, quantité in self.constructions[choix].items():
                if self.inventaire.objets.get(ressource, 0) < quantité * quantité_voulue:
                    can_construct = False
                    print(f"Vous n'avez pas assez de {ressource} pour construire {quantité_voulue} {choix}.")
            if can_construct:
                for ressource, quantité in self.constructions[choix].items():
                    self.inventaire.retirer_objet(ressource, quantité * quantité_voulue)
                self.inventaire.ajouter_objet(choix, quantité_voulue)
                print(f"Vous avez construit {quantité_voulue} {choix} !")
            else:
                return self.construire()
        elif choix.strip().lower() in ("retour", "aucun"):
            return
        else:
            print("Cet objet n'existe pas. Veuillez choisir un objet valide.")
            return self.construire()
        return self.construire()