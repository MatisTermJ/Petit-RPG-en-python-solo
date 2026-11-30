from player import Player
from inventaire import Inventaire

class Quete:
    def __init__(self, player = None, inventaire = None):
        self.amélioration_equipement = {"Equipement":{"Epée en pierre": {"Bâton": 2, "Pierres": 20},
                                                      "Epée en fer": {"Bâton": 3, "Lingot de fer": 5},
                                                      "Epée en acier": {"Bâton": 3, "Lingot d'acier'": 5},

                                                      "Arc renforcé en fer": {"Bâton": 5, "Lingot de fer": 4},
                                                      "Arc renforcé en acier": {"Bâton": 7, "Lingot d'acier": 3},

                                                      "Dague en pierre": {"Bâton": 1, "Pierres": 15},
                                                      "Dague en fer": {"Bâton": 2, "Lingot de fer": 4},
                                                      "Dague en acier": {"Bâton": 2, "Lingot d'acier": 3},
                                                      
                                                      

                                                      "Bouclier en pierre": {"Planche en bois": 2, "Pierres": 20},
                                                      "Bouclier en fer": {"Planche en bois": 3, "Lingot de fer": 5},
                                                      "Bouclier en acier": {"Planche en bois": 3, "Lingot d'acier": 4}},
                                        "Outils": {"Hache en pierre": {"Bâton": 3, "Pierres": 30},
                                                   "Hache en fer": {"Bâton": 4, "Lingot de fer": 7},
                                                   "Hache en acier": {"Bâton": 4, "Lingot d'acier": 6},
                                                   "Pioche en pierre": {"Bâton": 3, "Pierres": 30},
                                                   "Pioche en fer": {"Bâton": 4, "Lingot de fer": 7},
                                                   "Pioche en acier": {"Bâton": 4, "Lingot d'acier": 6}}
                                        }
        self.amélioration_armure = {"Casque": {"Casque en cuir": {"Cuir": 5},
                                                 "Casque en maille": {"Cuir": 10, "Maille": 2},
                                                 "Casque en fer": {"Cuir": 15, "Maille": 4, "Lingot de fer": 6},
                                                 "Casque en acier": {"Cuir": 20, "Maille": 8, "Lingot d'acier": 10}},
                                  "Plastron": {"Plastron en cuir": {"Cuir": 10},
                                               "Plastron en maille": {"Cuir": 15, "Maille": 5},
                                               "Plastron en fer": {"Cuir": 20, "Maille": 10, "Lingot de fer": 12},
                                               "Plastron en acier": {"Cuir": 25, "Maille": 15, "Lingot d'acier": 15}},
                                  "Jambières": {"Jambières en cuir": {"Cuir": 8},
                                                "Jambières en maille": {"Cuir": 12, "Maille": 3},
                                                "Jambières en fer": {"Cuir": 16, "Maille": 6, "Lingot de fer": 8},
                                                "Jambières en acier": {"Cuir": 20, "Maille": 12, "Lingot d'acier": 12}}
                                    }
        self.equipement = {"Equipement": {"Epée en pierre" : {"Attaque": 10},
                                         "Epée en fer": {"Attaque": 15},
                                         "Epée en acier": {"Attaque": 20},
                                         "Bouclier en pierre": {"Défense": 5},
                                         "Bouclier en fer": {"Défense": 7},
                                         "Bouclier en acier": {"Défense": 10}},
                          "Outils": {"Hache en pierre": {"Menuiserie": 5},
                                     "Hache en fer": {"Menuiserie": 10},
                                     "Hache en acier": {"Menuiserie": 15},
                                     "Pioche en pierre": {"Minage": 5},
                                     "Pioche en fer": {"Minage": 10},
                                     "Pioche en acier": {"Minage": 15}}
                          }
        self.palier_amélioration_outils = ["bois", "pierre", "fer", "acier"]
        self.palier_amélioration_armure = ["cuir", "maille", "fer", "acier"]
        self.quete = {}
        self.quete_index = 1
        self.quete_en_cours = {}
        self.tableau_quêtes = {}
        self.quete_accomplie = []
        self.quete_numero = 0
        self.choix = ""
        self.player = player if player is not None else Player()
        self.inventaire = inventaire if inventaire is not None else Inventaire()
        

        self.quete_ressource = "Vous devrez collecter les ressources suivantes : "
        self.quete_monstre = "Vous devrez vaincre les monstres suivants : "
        self.quete_boss = "Vous devrez vaincre le boss suivant : "
        
    
    def attribuer_quete(self):
        if self.player.choix == "Parler au forgeron":
            self.choix = input("Que voulez-vous forgez ? (Epée/Bouclier/Outils) ").strip().lower()
            if self.choix in ("epée", "épée", "epee") :
                self.améliorer_équipements()
            elif self.choix == "bouclier":
                self.améliorer_équipements()
            elif self.choix in ("outils", "outil"):
                self.améliorer_équipements()
            else:
                print("Réponse invalide.")
                self.attribuer_quete()
        elif self.player.choix == "Tableau des quêtes":
            pass
    
    def générer_quête(self, nombre_de_quêtes):
        '''Génère une quête aléatoire pour le joueur.
           La quête peut être de collecter des ressources, vaincre des monstres ou un boss.
           La fonction peut être étendue pour inclure d'autres types de quêtes.
        '''
        import random
        numéro_quete = len(self.quete_en_cours)
        récompense = 0
        for i in range(nombre_de_quêtes):
            types_de_quêtes = ["collecte"]
            type_quête = random.choice(types_de_quêtes)
            
            if type_quête == "collecte":
                nb_resources = random.randint(1, 3)  # Nombre de ressources différentes à collecter
                ressources = ["Bois", "Herbes"] # "Pierres", "Fer",
                compte_ressource = {}
                quete = self.quete_ressource
                for j in range(nb_resources):
                    ressource = random.choice(ressources)
                    if ressource == "Bois":
                        if self.player.player_stats["Métier_bûcheron"] > 3:
                            quantité = random.randint(15, 40)
                        else:
                            quantité = random.randint(5, 20)
                    elif ressource == "Pierres":
                        if self.player.player_stats["Métier_mineur"] > 3:
                            quantité = random.randint(15, 40)
                        else:
                            quantité = random.randint(5, 20)
                    elif ressource == "Fer":
                        if self.player.player_stats["Métier_mineur"] > 5:
                            quantité = random.randint(15, 40)
                        else:
                            quantité = random.randint(5, 20)
                    elif ressource == "Herbes":
                        quantité = random.randint(5, 15)
                    compte_ressource[ressource] = quantité
                compte_ressource = dict(sorted(compte_ressource.items()))
                for ressource, quantité in compte_ressource.items():
                    ressource_requise = f"{quantité} {ressource} ({self.inventaire.objets.get(ressource, 0)} / {quantité} possédés)"
                    quete += ressource_requise + ", "
                    récompense = récompense + (quantité * self.inventaire.val_objets[ressource]) + 3 * self.inventaire.val_objets[ressource]
                quete = quete.strip().rstrip(",")
                numéro_quete += 1
                compte_ressource["Récompense"] = f"{récompense} pièces d'or"
                self.quete[f"Quête {str(numéro_quete)} : {quete}"] = compte_ressource
                

            elif type_quête == "combat":
                '''monstres = ["Gobelin", "Orc", "Troll"]
                monstre = random.choice(monstres)
                quantité = random.randint(1, 5)
                self.quete = f"Vainquez {quantité} {monstre}."
                print(self.quete)'''
                pass
            elif type_quête == "boss":
                '''boss = "Dragon"
                self.quete = f"Vainquez le {boss}."
                print(self.quete)'''
                pass
        
            if numéro_quete != 0:
                self.tableau_quêtes[numéro_quete] = quete
            quete = ""
            récompense = 0

    def tableau_des_quêtes(self):
        a = 0
        x = 0
        if self.tableau_quêtes == {}:
            self.générer_quête(5)
        print("Tableau des quêtes :")
        self.update_quete(self.tableau_quêtes)
        for numéro, quête in self.tableau_quêtes.items():
            x += 1
            print(f"Quête {x} : {quête} pour {self.quete[f"Quête {numéro} : {self.tableau_quêtes[numéro]}"]["Récompense"]}.")
        for quete in self.quete_accomplie:
            if quete[1] == True:
                a += 1
        if a >= 1:      # S'il y a au moins un True alors le message de complétion apparaît
            choix_quête = int(input("Vous avez assez de ressources pour compléter une ou plusieurs quête(s). Laquelle voulez-vous compléter ? "))
            for numéro in self.quete_accomplie:
                if choix_quête == numéro[0] and numéro[1] == True:
                    self.récompense(self.quete[f"Quête {numéro[0]} : {self.tableau_quêtes[numéro[0]]}"]["Récompense"], numéro[0])
                    return
        choix = input("Voici les quêtes disponibles. Les quêtes ont été ajoutées à votre liste de quêtes en cours, consultable dans votre inventaire. ").lower().strip()
        if choix == "retour":
            return
        if self.quete_en_cours == {} or not self.tableau_quêtes[self.quete_index] in self.quete_en_cours[self.quete_index]:
            self.quete_en_cours[self.quete_index] = self.tableau_quêtes[int(choix)]
            self.quete_index += 1
            self.quete_numero = int(choix)
            print(f"Vous avez choisi la quête {choix} : {self.tableau_quêtes[int(choix)]}")
            
        else:
            print("Vous avez déjà cette quête en cours.")
            self.tableau_des_quêtes()

    def améliorer_équipements(self):
        quete_description = ""  # Utiliser une variable locale au lieu de self.quete
        
        # Déterminer le type d'équipement à chercher
        if self.choix in ("epée", "épée", "epee", "bouclier"):
            type_equip = "Equipement"
            item_type = "Equipement"
        elif self.choix in ("outils", "outil"):
            type_equip = "Outils"
            item_type = "Outils"
            print('Vous possédez ces outils : ')
            for equipement_possédé in self.inventaire.équipements[item_type]:
                print(equipement_possédé)
            self.choix = input("Lequel choisissez-vous ? ")
        else:
            print("Type d'équipement invalide.")
            return
            
        for equipement_possédé in self.inventaire.équipements[item_type]:
            palier_equipement = equipement_possédé.split()
            if palier_equipement[0].lower() == self.choix.lower():
                # Déterminer la liste des paliers selon le type
                paliers = self.palier_amélioration_outils
                
                for palier in range(len(paliers)):
                    if paliers[palier] == palier_equipement[-1]:
                        if not paliers[palier] == paliers[-1]:
                            nouv_palier = palier + 1
                            palier_equipement[-1] = paliers[nouv_palier]
                            equipement_possédé = ""
                            for i in palier_equipement:
                                equipement_possédé += i + " "
                            print(f"Pour améliorer votre {palier_equipement[0]} en {equipement_possédé.strip()}, vous avez besoin de :")
                            quete_description = f"Quête d'amélioration d'équipement : Amélioration d'/de {palier_equipement[0]} en {equipement_possédé} : "
                            for ressource, quantité in self.amélioration_equipement[type_equip][equipement_possédé.strip()].items():
                                ressource_requise = f"{quantité} {ressource} ({self.inventaire.objets.get(ressource, 0)} / {quantité} possédés)"
                                quete_description += ressource_requise + " "
                                print("- ", ressource_requise)
                            # Enregistrer la quête d'amélioration dans les dictionnaires de quêtes
                            numero_quete = len(self.quete_en_cours) + 1
                            # Créer un dictionnaire des ressources requises pour cette quête
                            compte_ressource = dict(self.amélioration_equipement[type_equip][equipement_possédé.strip()])
                            # Ajouter une clé Récompense (vide ou personnalisable)
                            compte_ressource["Récompense"] = "0 pièces d'or"
                            # Clefs cohérentes avec le format utilisé dans générer_quête
                            self.quete[f"Quête {numero_quete} : {quete_description}"] = compte_ressource
                            #self.tableau_quêtes[numero_quete] = quete_description
                            confirmation = input("Voulez-vous procéder à l'amélioration ? (oui/non) ").strip().lower()
                            if confirmation == "oui":
                                can_upgrade = True
                                for ressource, quantité in self.amélioration_equipement[type_equip][equipement_possédé.strip()].items():
                                    if self.inventaire.objets.get(ressource, 0) < quantité:
                                        can_upgrade = False
                                        print(f"Vous n'avez pas assez de {ressource} pour cette amélioration.")
                                if can_upgrade:
                                    for ressource, quantité in self.amélioration_equipement[type_equip][equipement_possédé.strip()].items():
                                        self.inventaire.retirer_objet(ressource, quantité)
                                    self.inventaire.équipements[item_type][equipement_possédé.strip()] = self.equipement[type_equip][equipement_possédé.strip()]
                                    print(f"Votre {palier_equipement[0]} a été améliorée en {equipement_possédé} !")
                                    # Ajouter la quête complétée au dictionnaire quete_en_cours
                                    self.quete_en_cours[numero_quete] = quete_description
                            elif confirmation == "non":
                                palier_equipement[-1] = paliers[palier]
                                print("Amélioration annulée.")
                            else:
                                print("Réponse invalide. Amélioration annulée.")
        
        self.player.choix = ""
        l = []
        for i in range(len(self.quete_en_cours)):
            l.append(self.quete_en_cours[i + 1])
        if quete_description not in l:
            self.quete_en_cours[len(self.quete_en_cours) + 1] = quete_description
        return
    
    def update_quete(self, dico):
        '''
        Pour le moment, ne gère que les quêtes de collecte d'un type de ressources
        Rajouter la récompense à la fin de la quête --> Retourner au tableau des quêtes puis appeler la fonction récompense(gain)
        Une fois la récompense donnée, supprimer la quête de quete_en_cours
        '''
        self.quete_accomplie = []
        quête_amélioration = "Quête d'amélioration"
        new_quete = self.quete_ressource
        ressources_dites = []
        ressource_print = []
        quêtes_temporaires = {}
        if dico != {}:
            for numéro, quete in dico.items():
                a = 1
                for i in self.quete.keys():
                    if f"Quête {a} : {quete}" == i:
                        numero_quete = a
                        compte_ressource = self.quete[i]
                    a += 1
                for ressource in sorted(self.inventaire.val_objets.keys()):
                    if ressource in dico[numéro]:
                        quantité_requise = self.quete[f"Quête {numero_quete} : {dico[numéro]}"][ressource]
                        quantité_possedée = self.inventaire.objets.get(ressource, 0)
                        if quantité_possedée >= quantité_requise:
                            if ressource not in ressources_dites:
                                if ressource not in ressource_print:
                                    print(f"Vous avez assez de/d' {ressource.lower()} pour compléter/avancer une ou des quête(s) !")
                                    ressource_print.append(ressource)
                                quete_accomplie = (numéro, True)
                                ressources_dites.append(ressource) 
                        else:
                            quete_accomplie = (numéro, False)
                        possédé = str(quantité_requise) + " " + ressource + f" ({quantité_possedée} / {quantité_requise} possédés), "
                        #if quête_amélioration in quete:
                            #new_quete = quete[:]
                        new_quete += possédé
                    ressources_dites = []
                self.quete_accomplie.append(quete_accomplie)
                new_quete = new_quete.strip().rstrip(",")
                dico[numéro] = new_quete
                self.quete_en_cours[numero_quete] = new_quete
                quêtes_temporaires[f"Quête {numero_quete} : {new_quete}"] = compte_ressource
                self.tableau_quêtes[numero_quete] = new_quete
                new_quete = self.quete_ressource  #Ligne qui doit être inutile
        for quete, ressource in quêtes_temporaires.items():
            self.quete[quete] = ressource
        
        
    
    def récompense(self, gain, numéro):         
        '''Gain : doit être sous forme de str lors de l'appel de fonction
           Exemples : Vous avez accompli la quête, vous remportez n pièces d'or
                      Vous remporter l'équipement suivant : ...
                      + vous gagner n exp
        '''
        récompense = gain.split()
        if "pièces" in récompense:
            print(f"Vous avez gagné {récompense[0]} pièces d'or !")
            if self.inventaire.argent + int(récompense[0]) < self.inventaire.max_argent:
                self.inventaire.argent += int(récompense[0])
            else:
                self.inventaire.argent = self.inventaire.max_argent
        if "l'équipement" in récompense:
            for type_objet in self.inventaire.équipements:          # équipement, armure, outils
                for équipement in self.inventaire.équipements[type_objet]:      # épée de ..., bouclier de ..., ect...
                    type_équipement = équipement.split()
                    if type_équipement[0] in gain:
                        équipement_remporté = type_équipement[0]
                        for i in range(-2, 0):
                            équipement_remporté += " " + récompense[i]
                        a = type_objet
            self.inventaire.équipements[a][équipement_remporté] = 10
            print(f"Vous avez gagné l'équipement suivant : {équipement_remporté} !")
            print(self.inventaire.équipements)
        for ressource in sorted(self.inventaire.val_objets.keys()):
            if ressource in self.tableau_quêtes[numéro]:
                quantité_requise = self.quete[f"Quête {numéro} : {self.tableau_quêtes[numéro]}"][ressource]
                self.inventaire.retirer_objet(ressource, quantité_requise)
        self.suppression_quête(numéro)
        
    def suppression_quête(self, numéro):
        temp = {}
        temp2 = {}
        temp3 = {}
        a = 1
        b = 1
        c = 1
        self.quete_en_cours.pop(numéro)
        self.quete.pop(f"Quête {numéro} : {self.tableau_quêtes[numéro]}")
        self.tableau_quêtes.pop(numéro)
        for quete in self.quete_en_cours.values():
            temp[a] = quete
            a += 1
        self.quete_en_cours = temp
        for quete in self.quete_en_cours.values():
            temp2[b] = quete
            b += 1
        self.tableau_quêtes = temp2
        for ressource in self.quete.values():
            temp3[f"Quête {c} : {self.tableau_quêtes[c]}"] = ressource
            c += 1
        self.quete = temp3