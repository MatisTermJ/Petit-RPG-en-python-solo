from random import *
class Combat:
    def __init__(self, player, enemy):
        self.player = player
        self.enemy = enemy
        

    def création_ennemi(self, nom_ennemi):
        pass
    
    def attaque(self):
        type_attaque = self.player.classe_attaque[self.player.classe]
        for attaque in type_attaque.keys():
            print(f"{attaque}")
        choix_attaque = input("Choisissez votre attaque : ").strip()
        if choix_attaque in type_attaque:
            chance_crit, multi_crit, précision, dégât_base, vol_de_vie, pénétration_armure = type_attaque[choix_attaque]
            # Calcul des dégâts, chances de critique, etc. à implémenter ici
            print(f"Vous utilisez {choix_attaque} !")
            if random() > précision:
                print("L'attaque rate !")
                dégâts_finaux = 0

            else:
                #réduction des dégâts en fonction de la défense de l'ennemi et de la pénétration d'armure
                reduction_dégâts = round(self.enemy.enemy_stats_base["Défense"] * (1 - pénétration_armure))
                
                dégâts_finaux = dégât_base - reduction_dégâts
                
                if random() <= chance_crit:
                    print("Coup critique !")
                    dégâts_finaux = multi_crit * dégât_base

                if vol_de_vie > 0:
                    soin = dégâts_finaux * vol_de_vie
                    """self.player.PV += soin"""
                    print(f"Vous récupérez {soin} PV grâce au vol de vie.")
            
            """self.enemy.PV -= dégâts_finaux"""
            print(f"Vous infligez {dégâts_finaux} dégâts à l'ennemi.")
        else:
            print("Attaque invalide.")
            self.attaque()
        
