from random import randint
from map import Map

class Inventaire:
    def __init__(self, game_map=None):
        self.objets = {}
        self.val_objets = {"Bois": 6, "Charbon": 3, "Fer": 8, "Pierres": 2, "Baies": 3, "Champignons": 3, "Pommes": 2, "Viandes": 10, "Herbes": 2, "Fleurs": 2, "Lingot de fer": 15, "Lingot d'acier": 40, "Maille": 20, "Cuir": 15, "Planche en bois": 20, "Bâton": 12}
        
        self.équipements = {"Equipement": {"Epée en pierre": {"Attaque": 5},
                                           "Bouclier en bois": {"Défense": 3}}, 
                            "Armure": {"Casque": {},
                                       "Plastron": {},
                                       "Jambières": {}
                                },
                            "Outils": {"Hache en bois":{"Menuiserie":1}}}
        self.max_objets = 20  # Limite de ressources dans l'inventaire
        self.argent = 0
        self.max_argent = 100
        self.map_player = None
        self.item = ""
        self.précédent_item = ""

        self.map = game_map if game_map is not None else Map()

    
    
    def ajouter_objet(self, nom, quantite):
        if nom in self.objets:
            if self.objets[nom] + quantite <= self.max_objets:
                self.objets[nom] += quantite
            else:
                self.objets[nom] = self.max_objets
        else:
            self.objets[nom] = quantite

    def retirer_objet(self, nom, quantite):
        if nom in self.objets:
            self.objets[nom] -= quantite
            if self.objets[nom] <= 0:
                self.objets[nom] = 0
        else:
            print(f"L'objet '{nom}' n'est pas dans l'inventaire.")

    def afficher_inventaire(self):
        if not self.objets:
            print("L'inventaire est vide.")
        else:
            for nom, quantite in self.objets.items():
                print(f"{nom}: {quantite}")

    def update_map_inventaire(self):
        if not self.map.map_générale[self.map.current_location[0]][self.map.current_location[1]] == 0:
            self.map.map_inventaire[self.map.current_location[0]][self.map.current_location[1]] = self.map.valeur_vers_nom(self.map.map_générale[self.map.current_location[0]][self.map.current_location[1]])
        else:
            self.map.map_inventaire[self.map.current_location[0]][self.map.current_location[1]] = 0
                  
    def afficher_quete(self):
        pass