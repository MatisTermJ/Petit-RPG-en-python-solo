from player import Player
from inventaire import Inventaire

class Shop:
    def __init__(self, player=None, inventaire=None):
        
        self.player = player if player is not None else Player()
        self.inventaire = inventaire if inventaire is not None else Inventaire()
        self.choix = None

        self.objets_vendre = {"Outils": {"Hache en bois": {"Coût": 30, "Stock": 1, "Menuiserie": 1}, 
                                         "Pioche en bois": {"Coût": 30, "Stock": 1, "Minage": 1}},
                              "Armure": {"Casque en fer": {"Coût": 100, "Stock": 1, "Défense": 5},
                                         "Plastron en fer": {"Coût": 150, "Stock": 1, "Défense": 7},
                                         "Jambières en fer": {"Coût": 100, "Stock": 1, "Défense": 6}},
                              "Amélioration": {"Amélioration de bourse": {"Coût": 40, "Stock": 1}, 
                                               "Amélioration d'inventaire": {"Coût": 50, "Stock": 1}},
                              "Items": {"Potion de soin": {"Coût": 20, "Stock": 3}}
            }
        
    def changer_stock(self):
        if self.player.player_stats["Niveau"] > 1:
            pass
    
    
    def acheter(self):
        for item in self.objets_vendre:
            print(item)
        print("Retour")
        self.choix = input("Que voulez-vous acheter ? ").strip()
        if self.choix in self.objets_vendre:
            for items in self.objets_vendre[self.choix]:
                if self.choix == "Outils":
                    if items in self.inventaire.équipements[self.choix]:
                        possédé = 1
                    else:
                        possédé = 0
                elif self.choix == "Armure":
                    armure = items.split()
                    if armure[0] in self.inventaire.équipements[self.choix]:
                        if items in self.inventaire.équipements[self.choix][armure[0]]:
                            possédé = 1
                        else:
                            possédé = 0
                elif self.choix == "Items":
                    if items in self.inventaire.objets:
                        possédé = self.inventaire.objets[items]
                    else:
                        possédé = 0
                else:
                    possédé = 0
                print(f"{items} : {self.objets_vendre[self.choix][items]['Coût']} pièces d'or (Stock : {self.objets_vendre[self.choix][items]['Stock']}) (Possédé(es) : {possédé})")
            achat = str(input("Que choisissez-vous ? "))
            if achat in self.objets_vendre[self.choix]:
                nombre = int(input(f" Combien en prendrez vous (Stock : {self.objets_vendre[self.choix][items]['Stock']}) (Possédé(es) : {possédé}) ? "))
                if self.inventaire.argent >= self.objets_vendre[self.choix][achat]["Coût"] * nombre and nombre <= self.objets_vendre[self.choix][items]['Stock']:
                    self.inventaire.argent -= self.objets_vendre[self.choix][achat]["Coût"] * nombre
                    self.objets_vendre[self.choix][achat]["Stock"] -= nombre
                    if self.choix == "Items":
                        self.inventaire.ajouter_objet(achat, nombre)
                    elif self.choix == "Armure":
                        armure = achat.split()
                        self.inventaire.équipements[self.choix][armure[0]][achat] = {"Défense": self.objets_vendre[self.choix][achat]["Défense"]}
                        self.inventaire.item = achat
                    elif self.choix == "Outils":
                        outils = achat.split()
                        if outils[0] == "Hache":
                            self.inventaire.équipements[self.choix][achat] = {"Menuiserie": self.objets_vendre[self.choix][achat]["Menuiserie"]}
                            self.inventaire.item = achat
                        elif outils[0] == "Pioche":
                            self.inventaire.équipements[self.choix][achat] = {"Minage": self.objets_vendre[self.choix][achat]["Minage"]}
                            self.inventaire.item = achat
                    elif self.choix == "Amélioration":
                        if achat == "Amélioration de bourse":
                            self.inventaire.max_argent += 50
                            print("Votre bourse peut maintenant contenir plus d'argent !")
                        elif achat == "Amélioration d'inventaire":
                            self.inventaire.max_objets += 10
                            print("Votre inventaire peut maintenant contenir plus d'objets !")
                    print(f"Vous avez acheté {nombre} {achat} pour {self.objets_vendre[self.choix][achat]['Coût'] * nombre} pièces d'or.")
                    print(f"Il vous reste {self.inventaire.argent} pièces d'or.")
                    if self.objets_vendre[self.choix][achat]["Stock"] == 0:
                        self.objets_vendre[self.choix].pop(achat)
                    self.acheter()
                elif self.objets_vendre[self.choix][items]['Stock'] < nombre:
                    print("Il n'y a pas assez de stock pour satisfaire votre demande")
                    self.acheter
                elif self.inventaire.argent < self.objets_vendre[self.choix][achat]["Coût"] * nombre:
                    print("Vous ne posséder pas assez d'argent.")
                    self.acheter
            elif achat.lower() == "retour":
                return self.acheter()
            else:
                print("Réponse invalide")
                return self.acheter()
        elif self.choix.lower() == "retour":
            # sortie vers le jeu principal
            return
        else:
            print("Réponse invalide")
            return self.acheter()
        
    
    
    def vendre(self):
        for item in self.inventaire.objets:
            print(f"{item} : {self.inventaire.objets[item]}")
        choix_vendre = input("Quel objet voulez-vous vendre ? ")
        if choix_vendre in self.inventaire.objets:
            quantité_vendre = int(input("Combien en voulez-vous vendre ? "))
            if quantité_vendre <= self.inventaire.objets[choix_vendre]:
                prix_vente = self.inventaire.val_objets[choix_vendre] * quantité_vendre
                if self.inventaire.argent + prix_vente > self.inventaire.max_argent:
                    prix_vente = self.inventaire.max_argent - self.inventaire.argent
                    print("Vous avez atteint la limite maximale d'argent dans votre bourse.")
                self.inventaire.argent += prix_vente
                self.inventaire.retirer_objet(choix_vendre, quantité_vendre)
                print(f"Vous avez vendu {quantité_vendre} {choix_vendre}(s) pour {prix_vente} pièces d'or.")
                print(f"Vous avez maintenant {self.inventaire.argent} pièces d'or.")
            else:
                print("Vous n'avez pas assez de cet objet.")
        elif choix_vendre.lower() == "retour":
            self.choix = "Retour"
            return
        else:
            print("Réponse invalide")
        return self.vendre()

