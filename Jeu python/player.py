from map import Map
from inventaire import Inventaire
from random import *

class Player:
    def __init__(self, game_map=None, inventaire=None):
        # variables joueur
        self.classe_stats = {
            "Guerrier": {"PV": 150, "PC": 15, "Attaque": 25, "Défense": 15, "Agilité": 7, "Niveau": 1, "Exp": 0},
            "Mage": {"PV": 100, "PC": 25, "Attaque": 17, "Défense": 10, "Agilité": 9, "Niveau": 1, "Exp": 0},
            "Assassin": {"PV": 120, "PC": 15, "Attaque": 18, "Défense": 12, "Agilité": 11, "Niveau": 1, "Exp": 0},
            "Archer": {"PV": 110, "PC": 12, "Attaque": 20, "Défense": 10, "Agilité": 12, "Niveau": 1, "Exp": 0}
        }
        """[chance de critique, multiplicateur de critique, précision, dégâts moyens, vol de vie, pénétration d'armure]"""
        self.classe_attaque = {
            "Guerrier": {"Grand coup": [0.25, 1.5, 0.85, randint(20, 30), 0, 0.1]},
            "Mage": {"Boule de feu": []},
            "Assassin": {"Attaque sournoise": []},
            "Archer": {"Tir à l'arc": []}
        }
        self.capacité = {"Menuiserie": 0, "Minage": 0, "Pêche": 0}  #stats des conférer par des items
        self.métier = {"Métier_bûcheron": 1, "Métier_mineur": 1, "Métier_pêcheur": 1, "Métier_chasseur": 1, "Métier_cueilleur": 1}    #niveau pour un certains métier, chasseur <=> niveau global du joueur
        self.métier_exp = {"Métier_bûcheron": 0, "Métier_mineur": 0, "Métier_pêcheur": 0, "Métier_chasseur": 0, "Métier_cueilleur": 0}
        self.player_stats = {}

        # utiliser la map fournie par Game si présente, sinon créer une nouvelle map
        self.map = game_map if game_map is not None else Map()
        self.exploration = False

        self.inventaire = inventaire if inventaire is not None else Inventaire()

        self.choix = None

        self.next_lvl_métier = 50
        self.next_lvl = 100

    def attribuer_classe(self):         #Appeler au lancement du jeu
        noms_classe = []
        for nom in self.classe_stats.keys():
            noms_classe.append(nom)
        classe_choisie = str(input(f"Choisissez une classe parmi les suivantes {noms_classe}: "))
        if classe_choisie in self.classe_stats:
            self.player_stats = self.classe_stats[classe_choisie].copy()
            for i in self.capacité:
                self.player_stats[i] = self.capacité[i]
            for j in self.métier:
                self.player_stats[j] = self.métier[j]
        else:
            print("Classe choisie invalide.")
            return self.attribuer_classe()
        
        for equipement in self.inventaire.équipements:
            if equipement == "Armure":
                for equipement_type in self.inventaire.équipements[equipement]:
                    for item in self.inventaire.équipements[equipement][equipement_type]:
                        for stat in self.inventaire.équipements[equipement][equipement_type][item]:
                            self.player_stats[stat] += self.inventaire.équipements[equipement][equipement_type][item][stat]
            for item in self.inventaire.équipements[equipement]:
                for stat in self.inventaire.équipements[equipement][item]:
                    self.player_stats[stat] += self.inventaire.équipements[equipement][item][stat]
                        
        stats_liste = ""
        for stat in self.player_stats:
            stats_liste = stats_liste + stat + " : " + str(self.player_stats[stat]) + "\n"
        print(f"Vous avez choisi la classe {classe_choisie} avec les statistiques suivantes:\n{stats_liste}")

    def update_stat(self):
        if self.inventaire.item != self.inventaire.précédent_item:
            # Retirer les stats de l'ancien item
            if self.inventaire.précédent_item != "":
                for equipement in self.inventaire.équipements:
                    for equipement_type in self.inventaire.équipements[equipement]:
                        if self.inventaire.précédent_item in self.inventaire.équipements[equipement][equipement_type]:
                            for stat in self.inventaire.équipements[equipement][equipement_type][self.inventaire.précédent_item]:
                                self.player_stats[stat] -= self.inventaire.équipements[equipement][equipement_type][self.inventaire.précédent_item][stat]
            # Ajouter les stats du nouvel item
            for equipement in self.inventaire.équipements:
                if equipement == "Armure":
                    for equipement_type in self.inventaire.équipements[equipement]:
                        if self.inventaire.item in self.inventaire.équipements[equipement][equipement_type]:
                            for stat in self.inventaire.équipements[equipement][equipement_type][self.inventaire.item]:
                                self.player_stats[stat] += self.inventaire.équipements[equipement][equipement_type][self.inventaire.item][stat]
                for item in self.inventaire.équipements[equipement]:
                    if self.inventaire.item in self.inventaire.équipements[equipement]:
                        for stat in self.inventaire.équipements[equipement][self.inventaire.item]:
                            self.player_stats[stat] += self.inventaire.équipements[equipement][self.inventaire.item][stat]
            self.inventaire.précédent_item = self.inventaire.item
        #print(self.player_stats)

    def actions(self):
        liste_action = []
        for action in self.map.map_action[self.map.valeur_vers_nom(self.map.map_générale[self.map.current_location[0]][self.map.current_location[1]])]['Actions']:                
            liste_action.append(action)
        print(f"Actions disponibles dans la zone {self.map.valeur_vers_nom(self.map.map_générale[self.map.current_location[0]][self.map.current_location[1]])} : {liste_action}")
        self.choix = input("Que voulez-vous faire ? ")
        if self.choix in liste_action:
            if self.choix == "Explorer":
                self.exploration = True
                return self.explorer()
            if self.choix == "Collecter des ressources":
                return self.collecter_ressources()
            if self.choix == "Se déplacer":
                self.exploration = False
                return self.déplacer_joueur()
            if self.choix == "Aller au magasin":
                return
            if self.choix == "Parler au forgeron":
                return
            if self.choix == "Tableau des quêtes":
                return
            if self.choix == "Table de craft":
                return
            if self.choix == "Inventaire":
                self.action_inventaire()
                return
            
        else:
            print("Choix incompris")
        return self.actions()
        
    def explorer(self):
        if self.exploration:
            print(f"Vous explorez la zone: {self.map.valeur_vers_nom(self.map.map_générale[self.map.current_location[0]][self.map.current_location[1]])}")
            # Nord
            if self.map.current_location[0] - 1 >= 0 and self.map.map_générale[self.map.current_location[0] - 1][self.map.current_location[1]] != 0:    
                print(f"Au Nord, il y a : {self.map.valeur_vers_nom(self.map.map_générale[self.map.current_location[0] - 1][self.map.current_location[1]])}")
            else:
                print("Vous ne pouvez pas aller plus au Nord, vous sortiriez de la carte.")
            # Sud
            if self.map.current_location[0] + 1 <= 9 and self.map.map_générale[self.map.current_location[0] + 1][self.map.current_location[1]] != 0:    
                    print(f"Au Sud, il y a : {self.map.valeur_vers_nom(self.map.map_générale[self.map.current_location[0] + 1][self.map.current_location[1]])}")
            else:
                print("Vous ne pouvez pas aller plus au Sud, vous sortiriez de la carte.")
            # Ouest
            if self.map.current_location[1] - 1 >= 0 and self.map.map_générale[self.map.current_location[0]][self.map.current_location[1] - 1] != 0:    
                print(f"A l'Ouest, il y a : {self.map.valeur_vers_nom(self.map.map_générale[self.map.current_location[0]][self.map.current_location[1] - 1])}")
            else:
                print("Vous ne pouvez pas aller plus à l'Ouest, vous sortiriez de la carte.")
            # Est
            if self.map.current_location[1] + 1 <= 9 and self.map.map_générale[self.map.current_location[0]][self.map.current_location[1] + 1] != 0:    
                print(f"A l'Est, il y a : {self.map.valeur_vers_nom(self.map.map_générale[self.map.current_location[0]][self.map.current_location[1] + 1])}")
            else:
                print("Vous ne pouvez pas aller plus à l'Est, vous sortiriez de la carte.")
        else:
            print("Action d'exploration non disponible ici")
        
        return self.actions()

    def déplacer_joueur(self):
        direction = input("Dans quelle direction voulez-vous aller ? (Nord, Ouest, Sud ou Est) ")
        if direction == "Nord":
            if self.map.current_location[0] - 1 >= 0 and self.map.map_générale[self.map.current_location[0] - 1][self.map.current_location[1]] != 0:
                self.map.current_location = (self.map.current_location[0] - 1, self.map.current_location[1])
                print(f"Vous vous déplacez au Nord vers un(e) {self.map.valeur_vers_nom(self.map.map_générale[self.map.current_location[0]][self.map.current_location[1]])}")
            else:
                print("Déplacement impossible au Nord.")
        if direction == "Sud":
            if self.map.current_location[0] + 1 >= 0 and self.map.map_générale[self.map.current_location[0] + 1][self.map.current_location[1]] != 0:
                self.map.current_location = (self.map.current_location[0] + 1, self.map.current_location[1])
                print(f"Vous vous déplacez au Sud vers un(e) {self.map.valeur_vers_nom(self.map.map_générale[self.map.current_location[0]][self.map.current_location[1]])}")
            else:
                print("Déplacement impossible au Sud.")
        if direction == "Est":
            if self.map.current_location[1] + 1 >= 0 and self.map.map_générale[self.map.current_location[0]][self.map.current_location[1] + 1] != 0:
                self.map.current_location = (self.map.current_location[0], self.map.current_location[1] + 1)
                print(f"Vous vous déplacez à l'Est vers un(e) {self.map.valeur_vers_nom(self.map.map_générale[self.map.current_location[0]][self.map.current_location[1]])}")
            else:
                print("Déplacement impossible à l'Est.")
        if direction == "Ouest":
            if self.map.current_location[1] - 1 >= 0 and self.map.map_générale[self.map.current_location[0]][self.map.current_location[1] - 1] != 0:
                self.map.current_location = (self.map.current_location[0], self.map.current_location[1] - 1)
                print(f"Vous vous déplacez à l'Ouest vers un(e) {self.map.valeur_vers_nom(self.map.map_générale[self.map.current_location[0]][self.map.current_location[1]])}")
            else:
                print("Déplacement impossible à l'Ouest.")
        self.inventaire.update_map_inventaire()
        return self.actions()

    def collecter_ressources(self):
        actions_possibles = self.map.map_ressources[self.map.valeur_vers_nom(self.map.map_générale[self.map.current_location[0]][self.map.current_location[1]])] + ["Continuer l'exploration"]
        print(f"Actions possibles à faire dans la zone : {actions_possibles}")
        choix = input("Que voulez-vous faire ? ").strip().lower()
        if choix == "couper du bois":
            métier = "Métier_bûcheron"
            if self.player_stats["Menuiserie"] > 0:
                quantité = (1, 4)
                exp = 5
                bonus = 0.07 * self.player_stats["Menuiserie"]
            else:
                print("Action irréalisable, vous ne posséder pas de hache")
                return self.collecter_ressources()
        elif choix == "cueillir des baies":
            quantité = (1, 5)
            métier = "Métier_cueilleur"
            exp = 3
            bonus = 0
        elif choix == "ramasser des champignons":
            quantité = (1, 4)
            métier = "Métier_cueilleur"
            exp = 4
            bonus = 0
        elif choix == "collecter des pommes":
            quantité = (1, 3)
            métier = "Métier_cueilleur"
            exp = 4
            bonus = 0
        elif choix == "obtenir des gigots de viandes":
            quantité = (1, 2)
            métier = "Métier_chasseur"
            exp = 6
            bonus = 0.07 * self.player_stats["Agilité"]
        elif choix == "récolter des herbes":
            quantité = (1, 4)
            métier = "Métier_cueilleur"
            exp = 4
            bonus = 0
        elif choix == "ramasser des fleurs":
            quantité = (1, 3)
            métier = "Métier_cueilleur"
            exp = 3
            bonus = 0
        elif choix == "miner du fer":
            métier = "Métier_mineur"
            if self.player_stats["Minage"] > 0:
                quantité = (1, 3)
                exp = 7
                bonus = 0.07 * self.player_stats["Minage"]
            else:
                print("Action irréalisable, vous ne posséder pas de pioche")
                return self.collecter_ressources()
        elif choix == "miner du charbon":
            métier = "Métier_mineur"
            if self.player_stats["Minage"] > 0:
                quantité = (2, 4)
                exp = 5
                bonus = 0.07 * self.player_stats["Minage"]
            else:
                print("Action irréalisable, vous ne posséder pas de pioche")
                return self.collecter_ressources()
        elif choix == "miner des pierres":
            métier = "Métier_mineur"
            if self.player_stats["Minage"] > 0:
                quantité = (1, 3)
                exp = 3
                bonus = 0.07 * self.player_stats["Minage"]
            else:
                print("Action irréalisable, vous ne posséder pas de pioche")
                return self.collecter_ressources()
        elif choix == "continuer l'exploration":
            return self.actions()
        
        matériau = choix.split()[-1].capitalize()
        return self.actions_collecte(matériau, métier, quantité, bonus, exp)
    
    def actions_collecte(self, matériau, métier, quantité, bonus, exp):
        '''
        matériau : str --> type de ressource à collecter (Bois, Fer, Charbon, Pierres, Baies, Champignons, Pommes, Viande, Herbes, Fleurs)
        métier : str --> métier associé à la ressource (Métier_bûcheron, ect...)
        quantité : int, tuple (randint) --> quantité de ressource à collecter
        bonus : float --> bonus de récolte en fonction du niveau de la capacité
        '''
        if matériau in self.inventaire.objets and self.inventaire.objets[matériau] >= self.inventaire.max_objets:
            print(f"Vous ne pouvez pas récolter plus de {matériau}, votre inventaire est plein pour cet objet.")
            return self.collecter_ressources()
        else:
            print(f"Vous collectez du/de la/des {matériau.lower()}...")
            if isinstance(quantité, tuple):     #vérifie si quantité est bien un tuple
                quantite_ressource = round(randint(quantité[0], quantité[1]) * (bonus + 1))
            else:
                quantite_ressource = round(quantité * (bonus + 1))
            if matériau in self.inventaire.objets and self.inventaire.objets[matériau] + quantite_ressource >= self.inventaire.max_objets:
                quantite_ressource = self.inventaire.max_objets - self.inventaire.objets[matériau]
            self.inventaire.ajouter_objet(matériau, quantite_ressource)
            exp_ressource = exp * quantite_ressource
            print(f"Vous avez récolté {quantite_ressource} unité(s) de {matériau.lower()}.")
            self.exp(exp_ressource, métier)
            return self.collecter_ressources()

    def action_inventaire(self):
        self.choix = input("Que voulez vous consulter (Carte/Quête(s)/Ressources) ? ").strip().lower()
        if self.choix == "carte":
            self.map.afficher_map_inventaire()
            self.action_inventaire()
        elif self.choix in ("quêtes", "quête", "quetes", "quete"):
            return
        elif self.choix == "ressources":
            self.inventaire.afficher_inventaire()
            self.action_inventaire()
        elif self.choix == "retour":
            self.actions()
        else:
            print("Choix incompris")
            self.action_inventaire()

    def exp(self, exp, métier):
        '''
        exp : int --> valeur d'exp à ajouter à un certain métier
        métier : str --> exemple : "Métier_bûcheron"
        '''
        if métier in self.player_stats:
            niveau = self.player_stats[métier]
            self.métier_exp[métier] += exp
            print(f"Vous avez gagner {exp} points d'exp.")
            while self.métier_exp[métier] >= self.next_lvl_métier:
                niveau += 1
                self.next_lvl_métier = round(self.next_lvl_métier * 1.7)
                print(f"Vous passer au niveau {niveau} du {métier} !")
            self.player_stats[métier] = niveau
            print(f"Pour le métier {métier}, vous êtes niveau {niveau} : {self.métier_exp[métier]}/{self.next_lvl_métier}")

    def level_up(self, exp):
        niveau = self.player_stats["Niveau"]
        points_amélioration = 0
        self.player_stats["Exp"] += exp
        print(f"Vous avez gagner {exp} points d'exp.")
        while self.player_stats["Exp"] >= self.next_lvl:
            points_amélioration += 1
            niveau += 1
            self.next_lvl = round(self.next_lvl * 1.7)
            print(f"Vous passez au niveau {niveau} !")
        self.player_stats["Niveau"] = niveau
        print(f"Vous êtes niveau {niveau} : {self.player_stats['Exp']}/{self.next_lvl}")
        if points_amélioration > 0:
            print(f"Vous avez {points_amélioration} point(s) d'amélioration à répartir entre vos statistiques.")
            for i in range(points_amélioration):
                stat_choisie = input("Quelle statistique voulez-vous améliorer ? (PV, Attaque, Défense, Agilité) ").strip().lower()
                if stat_choisie  == "pv":
                    self.player_stats[stat_choisie] += 5
                    print(f"Vos {stat_choisie} ont été améliorés de 5 !")
                elif stat_choisie == "attaque":
                    self.player_stats[stat_choisie] += 3
                    print(f"Votre {stat_choisie} a été améliorée de 3 !")
                elif stat_choisie == "défense":
                    self.player_stats[stat_choisie] += 2
                    print(f"Votre {stat_choisie} a été améliorée de 2 !")
                elif stat_choisie == "agilité":
                    self.player_stats[stat_choisie] += 1
                    print(f"Votre {stat_choisie} a été améliorée de 1 !")
                else:
                    print("Statistique invalide, point d'amélioration perdu.")
        
class Ennemi:
    def __init__(self, player):
        self.player = player

        self.enemy_stats_base = {
            "Gobelin": {"PV": 50, "Attaque": 15, "Défense": 5, "Agilité": 8},
            "Orc": {"PV": 80, "Attaque": 18, "Défense": 10, "Agilité": 5},
            "Slime": {"PV": 40, "Attaque": 10, "Défense": 3, "Agilité": 7}
        }
        """[chance de critique, multiplicateur de critique, précision, dégâts moyens, vol de vie, pénétration d'armure]"""
        """Valeur à équilibrer après avoir fait des tests de combat"""
        
        self.arme = {
            "Gobelin": {"Dague rouillée": [0.1, 1.2, 0.8, randint(5, 10), 0, 0.05], "Masse d'arme": [0.05, 1.1, 0.7, randint(8, 12), 0, 0.02]},
            "Orc": {"Hache de guerre": [0.15, 1.3, 0.75, randint(10, 15), 0, 0.1], "Massue": [0.1, 1.2, 0.7, randint(12, 18), 0, 0.05]},
        }
        self.arme_équipée = None

        self.niveau = self.player.player_stats["Niveau"]

        """[quantitée, chance d'obtenir la ressource]"""
        self.loot_enemy = {
            "Gobelin": {"Charbon": [(1, 3), 0.6], "Fer": [1, 0.4], "Arme": [1, 0.175]}, "Pièces d'or": [(1, 5), 0.5],
            "Orc": {"Ferraille": [(2, 5), 0.7], "Fer": [(1, 2), 0.5], "Arme": [1, 0.175], "Pièces d'or": [(3, 7), 0.6]},
            "Slime": {"Gelée": [(1, 4), 0.8]}
        }


    def ennemi_level_up(self, name_ennemi):
        points_amélioration = self.niveau - 1
        if points_amélioration > 0:
            for i in range(points_amélioration):
                stat_choisie = choice(["PV", "Attaque", "Défense", "Agilité"])
                if stat_choisie  == "PV":
                    self.enemy_stats_base[name_ennemi][stat_choisie] += 5
                elif stat_choisie == "Attaque":
                    self.enemy_stats_base[name_ennemi][stat_choisie] += 3
                elif stat_choisie == "Défense":
                    self.enemy_stats_base[name_ennemi][stat_choisie] += 2
                elif stat_choisie == "Agilité":
                    self.enemy_stats_base[name_ennemi][stat_choisie] += 1
    
    def équiper_arme(self, name_ennemi):
        if name_ennemi in self.arme:
            arme_choisie = choice(list(self.arme[name_ennemi].keys()))
            self.arme_équipée = {arme_choisie: self.arme[name_ennemi][arme_choisie]}
    
    def loot(self, name_ennemi):
        if name_ennemi in self.loot_enemy:
            loot_obtenu = {}
            for ressource in self.loot_enemy[name_ennemi]:
                if random() <= self.loot_enemy[name_ennemi][ressource][1]:  #vérifie si le loot tombe en fonction de la chance
                    quantité = randint(*self.loot_enemy[name_ennemi][ressource][0])  #quantité de ressource obtenue, augmente avec le niveau de l'ennemi
                    loot_obtenu[ressource] = quantité
            for k, v in loot_obtenu.items():
                self.player.inventaire.objets[k] = self.player.inventaire.objets.get(k, 0) + v  #ajoute les ressources obtenues à l'inventaire du joueur
            print(f"Vous avez obtenu le loot suivant : {loot_obtenu}")