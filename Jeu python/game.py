from player import Player
from map import Map
from inventaire import Inventaire
from shop import Shop
from quête import Quete
from interface import Couleur
from construction import Construction

class Game:
    def __init__(self):
        self.player = Player()
        
        # créer la map et l'inventaire partagés, puis créer le player en leur passant l'inventaire
        self.map = Map()
        self.inventaire = Inventaire(self.map)
        # si Player accepte (map, inventaire). Si Player n'accepte pas inventaire, montrez player.py.
        self.player = Player(self.map, self.inventaire)
        self.shop = Shop(self.player, self.inventaire)
        self.quete = Quete(self.player, self.inventaire)
        self.construction = Construction(self.inventaire)
        self.couleur = Couleur()

        self.running = False


    
    def start(self):
        print("Bienvenue dans le monde d'Hyrule !")
        self.map.créer_map()
        self.inventaire.update_map_inventaire()
        self.player.attribuer_classe()
        self.run()
        
        
    
    def run(self):
        self.running = True
        while self.running:
            #self.quete.update_quete(self.quete.quete_en_cours)
            self.player.actions()
            
            # Action dans l'inventaire
            if self.player.choix in ("quêtes", "quête", "quetes", "quete"):
                print(self.quete.quete_en_cours)
                self.quete.update_quete(self.quete.quete_en_cours)
                print(self.quete.quete_en_cours)
                print("Quête(s) en cours :")
                for quete in self.quete.quete_en_cours.values():
                    print(f"-{quete}")
                self.player.action_inventaire()
            
            if self.map.map_inventaire[self.map.current_location[0]][self.map.current_location[1]] == 0:
                self.inventaire.afficher_map()
                
            if self.player.choix == "Aller au magasin":
                choix = input("Que voulez vous faire ? (Acheter/Vendre) ").strip().lower()
                if choix == "acheter":
                    self.shop.acheter()
                    # remettre à jour l'affichage et les stats après achats
                    self.player.update_stat()
                elif choix == "vendre":
                    self.shop.vendre()
            if self.shop.choix == "Retour":    
                pass
            
            if self.player.choix == "Parler au forgeron":
                self.quete.attribuer_quete()
            
            if self.player.choix == "Tableau des quêtes":
                self.quete.tableau_des_quêtes()
            
            if self.player.choix == "Table de craft":
                self.construction.construire()