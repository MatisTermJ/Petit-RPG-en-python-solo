from random import choice, randint
import re  # pour enlever les séquences ANSI lors du calcul des longueurs visibles

class Map:
    def __init__(self):
        self.map_action = {
            "Forêt": { "Actions": ["Explorer", "Collecter des ressources", "Se reposer", "Inventaire", "Se déplacer"]}, 
            "Plaine": {"Actions": ["Explorer", "Collecter des ressources", "Se reposer", "Inventaire", "Se déplacer"]}, 
            "Montagne": {"Actions": ["Explorer", "Collecter des ressources", "Se reposer", "Inventaire", "Se déplacer"]},
            "Lac": {"Actions": ["Explorer", "Pêcher", "Se reposer", "Inventaire", "Se déplacer"]},
            "Village": {"Actions": ["Explorer", "Parler au forgeron", "Aller au magasin", "Inventaire", "Tableau des quêtes", "Table de craft", "Se déplacer"]},
            "Château": {"Actions": ["Explorer", "Rencontrer le roi", "Se reposer","Inventaire", "Se déplacer"]},
            "Caverne": { "Actions": ["Explorer", "Chercher des trésors", "Se reposer", "Inventaire", "Se déplacer"]},
            "Marais": {"Actions": ["Explorer", "Collecter des ressources", "Se reposer", "Inventaire", "Se déplacer"]},
        }           #A définir correctement puis créer une méthode pour naviguer dans la map et effectuer des actions selon la zone
        self.map_number = {
            "Forêt" : 1,
            "Plaine" : 2,
            "Montagne" : 3,
            "Lac" : 4,
            "Village" : 5,
            "Château" : 6,
            "Caverne" : 7,
            "Marais" : 8
        }
        self.map_ressources = {
            "Forêt": ["Couper du bois", "Cueillir des baies", "Ramasser des champignons", "Collecter des pommes", "Obtenir des gigots de viandes", "Récolter des herbes"],
            "Plaine": ["Récolter des herbes", "Collecter des pommes", "Ramasser des fleurs"],
            "Montagne": ["Miner du fer", "Miner du charbon", "Miner des pierres précieuses", "Miner des pierres"],
            "Lac": ["Pêcher des poissons", "Collecter des algues"],
            "Marais": ["Collecter des herbes", "Collecter de l'argile (en développement)"]
        }
        self.number_to_map = {v: k for k, v in self.map_number.items()}

        self.map_générale = [
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        ]
        # map_inventaire est une grille indépendantes (initialement que des zéros)
        self.map_inventaire = [["Inconnu" for _ in range(len(self.map_générale[0]))] for _ in range(len(self.map_générale))]
        self.current_location = (0, 0)
        self.last_location = None
        self.x = 0
        self.y = 0

    def générer_map(self):
        for map in self.map_number.keys():
            self.x = randint(0, 9)
            self.y = randint(0, 9)
            self.map_générale[self.y][self.x] = self.map_number[map]
        # Ajouter la génération des autres zones autour de la plaine
        max_interations = 20000
        iteration = 0
        while any(0 in ligne for ligne in self.map_générale) and iteration < max_interations:
            iteration += 1
            map_suivante = randint(1, 100)
            for xx in range(10):
                for yy in range(10):
                    # Génération des zones autour de la plaine, village, forêt et montagne avec un taux plus ou moins élevé
                    if self.map_générale[yy][xx] == self.map_number["Plaine"]:
                        if map_suivante <= 60:
                            a = randint(1, 4)
                            if a == 1 and xx < 9 and self.map_générale[yy][xx+1] == 0:
                                self.map_générale[yy][xx+1] = self.map_number["Plaine"]
                            elif a == 2 and xx > 0 and self.map_générale[yy][xx-1] == 0:
                                self.map_générale[yy][xx-1] = self.map_number["Plaine"]
                            elif a == 3 and yy < 9 and self.map_générale[yy+1][xx] == 0:
                                self.map_générale[yy+1][xx] = self.map_number["Plaine"]
                            elif a == 4 and yy > 0 and self.map_générale[yy-1][xx] == 0:
                                self.map_générale[yy-1][xx] = self.map_number["Plaine"]
                        elif map_suivante > 60 and map_suivante <= 80:
                            a = randint(1, 4)
                            if a == 1 and xx < 9 and self.map_générale[yy][xx+1] == 0:
                                self.map_générale[yy][xx+1] = self.map_number["Forêt"]
                            elif a == 2 and xx > 0 and self.map_générale[yy][xx-1] == 0:
                                self.map_générale[yy][xx-1] = self.map_number["Forêt"]
                            elif a == 3 and yy < 9 and self.map_générale[yy+1][xx] == 0:
                                self.map_générale[yy+1][xx] = self.map_number["Forêt"]
                            elif a == 4 and yy > 0 and self.map_générale[yy-1][xx] == 0:
                                self.map_générale[yy-1][xx] = self.map_number["Forêt"]
                        elif map_suivante > 80 and map_suivante <= 90:
                            a = randint(1, 4)
                            if a == 1 and xx < 9 and self.map_générale[yy][xx+1] == 0:
                                self.map_générale[yy][xx+1] = self.map_number["Village"]
                            elif a == 2 and xx > 0 and self.map_générale[yy][xx-1] == 0:
                                self.map_générale[yy][xx-1] = self.map_number["Village"]
                            elif a == 3 and yy < 9 and self.map_générale[yy+1][xx] == 0:
                                self.map_générale[yy+1][xx] = self.map_number["Village"]
                            elif a == 4 and yy > 0 and self.map_générale[yy-1][xx] == 0:
                                self.map_générale[yy-1][xx] = self.map_number["Village"]
                        elif map_suivante > 90 and map_suivante <= 95:
                            a = randint(1, 4)
                            if a == 1 and xx < 9 and self.map_générale[yy][xx+1] == 0:
                                self.map_générale[yy][xx+1] = self.map_number["Lac"]
                            elif a == 2 and xx > 0 and self.map_générale[yy][xx-1] == 0:
                                self.map_générale[yy][xx-1] = self.map_number["Lac"]
                            elif a == 3 and yy < 9 and self.map_générale[yy+1][xx] == 0:
                                self.map_générale[yy+1][xx] = self.map_number["Lac"]
                            elif a == 4 and yy > 0 and self.map_générale[yy-1][xx] == 0:
                                self.map_générale[yy-1][xx] = self.map_number["Lac"]
                        elif map_suivante > 95:
                            a = randint(1, 4)
                            if a == 1 and xx < 9 and self.map_générale[yy][xx+1] == 0:
                                self.map_générale[yy][xx+1] = self.map_number["Marais"]
                            elif a == 2 and xx > 0 and self.map_générale[yy][xx-1] == 0:
                                self.map_générale[yy][xx-1] = self.map_number["Marais"]
                            elif a == 3 and yy < 9 and self.map_générale[yy+1][xx] == 0:
                                self.map_générale[yy+1][xx] = self.map_number["Marais"]
                            elif a == 4 and yy > 0 and self.map_générale[yy-1][xx] == 0:
                                self.map_générale[yy-1][xx] = self.map_number["Marais"]
                    if self.map_générale[yy][xx] == self.map_number["Village"]:
                        if map_suivante <= 3:
                            a = randint(1, 4)
                            if a == 1 and xx < 9 and self.map_générale[yy][xx+1] == 0:
                                self.map_générale[yy][xx+1] = self.map_number["Château"]
                            elif a == 2 and xx > 0 and self.map_générale[yy][xx-1] == 0:
                                self.map_générale[yy][xx-1] = self.map_number["Château"]
                            elif a == 3 and yy < 9 and self.map_générale[yy+1][xx] == 0:
                                self.map_générale[yy+1][xx] = self.map_number["Château"]
                            elif a == 4 and yy > 0 and self.map_générale[yy-1][xx] == 0:
                                self.map_générale[yy-1][xx] = self.map_number["Château"]
                        if map_suivante > 3 and map_suivante <= 30:
                            a = randint(1, 4)
                            if a == 1 and xx < 9 and self.map_générale[yy][xx+1] == 0:
                                self.map_générale[yy][xx+1] = self.map_number["Forêt"]
                            elif a == 2 and xx > 0 and self.map_générale[yy][xx-1] == 0:
                                self.map_générale[yy][xx-1] = self.map_number["Forêt"]
                            elif a == 3 and yy < 9 and self.map_générale[yy+1][xx] == 0:
                                self.map_générale[yy+1][xx] = self.map_number["Forêt"]
                            elif a == 4 and yy > 0 and self.map_générale[yy-1][xx] == 0:
                                self.map_générale[yy-1][xx] = self.map_number["Forêt"]
                        if map_suivante > 30:
                            a = randint(1, 4)
                            if a == 1 and xx < 9 and self.map_générale[yy][xx+1] == 0:
                                self.map_générale[yy][xx+1] = self.map_number["Plaine"]
                            elif a == 2 and xx > 0 and self.map_générale[yy][xx-1] == 0:
                                self.map_générale[yy][xx-1] = self.map_number["Plaine"]
                            elif a == 3 and yy < 9 and self.map_générale[yy+1][xx] == 0:
                                self.map_générale[yy+1][xx] = self.map_number["Plaine"]
                            elif a == 4 and yy > 0 and self.map_générale[yy-1][xx] == 0:
                                self.map_générale[yy-1][xx] = self.map_number["Plaine"]
                    if self.map_générale[yy][xx] == self.map_number["Forêt"]:
                        if map_suivante <= 20:
                            a = randint(1, 4)
                            if a == 1 and xx < 9 and self.map_générale[yy][xx+1] == 0:
                                self.map_générale[yy][xx+1] = self.map_number["Forêt"]
                            elif a == 2 and xx > 0 and self.map_générale[yy][xx-1] == 0:
                                self.map_générale[yy][xx-1] = self.map_number["Forêt"]
                            elif a == 3 and yy < 9 and self.map_générale[yy+1][xx] == 0:
                                self.map_générale[yy+1][xx] = self.map_number["Forêt"]
                            elif a == 4 and yy > 0 and self.map_générale[yy-1][xx] == 0:
                                self.map_générale[yy-1][xx] = self.map_number["Forêt"]
                        if map_suivante > 20 and map_suivante <= 40:
                            a = randint(1, 4)
                            if a == 1 and xx < 9 and self.map_générale[yy][xx+1] == 0:
                                self.map_générale[yy][xx+1] = self.map_number["Montagne"]
                            elif a == 2 and xx > 0 and self.map_générale[yy][xx-1] == 0:
                                self.map_générale[yy][xx-1] = self.map_number["Montagne"]
                            elif a == 3 and yy < 9 and self.map_générale[yy+1][xx] == 0:
                                self.map_générale[yy+1][xx] = self.map_number["Montagne"]
                            elif a == 4 and yy > 0 and self.map_générale[yy-1][xx] == 0:
                                self.map_générale[yy-1][xx] = self.map_number["Montagne"]
                        if map_suivante > 40 and map_suivante <= 60:
                            a = randint(1, 4)
                            if a == 1 and xx < 9 and self.map_générale[yy][xx+1] == 0:
                                self.map_générale[yy][xx+1] = self.map_number["Plaine"]
                            elif a == 2 and xx > 0 and self.map_générale[yy][xx-1] == 0:
                                self.map_générale[yy][xx-1] = self.map_number["Plaine"]
                            elif a == 3 and yy < 9 and self.map_générale[yy+1][xx] == 0:
                                self.map_générale[yy+1][xx] = self.map_number["Plaine"]
                            elif a == 4 and yy > 0 and self.map_générale[yy-1][xx] == 0:
                                self.map_générale[yy-1][xx] = self.map_number["Plaine"]
                    if self.map_générale[yy][xx] == self.map_number["Montagne"]:
                        if map_suivante >= 80:
                            a = randint(1, 4)
                            if a == 1 and xx < 9 and self.map_générale[yy][xx+1] == 0:
                                self.map_générale[yy][xx+1] = self.map_number["Caverne"]
                            elif a == 2 and xx > 0 and self.map_générale[yy][xx-1] == 0:
                                self.map_générale[yy][xx-1] = self.map_number["Caverne"]
                            elif a == 3 and yy < 9 and self.map_générale[yy+1][xx] == 0:
                                self.map_générale[yy+1][xx] = self.map_number["Caverne"]
                            elif a == 4 and yy > 0 and self.map_générale[yy-1][xx] == 0:
                                self.map_générale[yy-1][xx] = self.map_number["Caverne"]
                        if map_suivante > 20 and map_suivante <= 40:
                            a = randint(1, 4)
                            if a == 1 and xx < 9 and self.map_générale[yy][xx+1] == 0:
                                self.map_générale[yy][xx+1] = self.map_number["Forêt"]
                            elif a == 2 and xx > 0 and self.map_générale[yy][xx-1] == 0:
                                self.map_générale[yy][xx-1] = self.map_number["Forêt"]
                            elif a == 3 and yy < 9 and self.map_générale[yy+1][xx] == 0:
                                self.map_générale[yy+1][xx] = self.map_number["Forêt"]
                            elif a == 4 and yy > 0 and self.map_générale[yy-1][xx] == 0:
                                self.map_générale[yy-1][xx] = self.map_number["Forêt"]
                    if self.map_générale[yy][xx] == self.map_number["Caverne"]:
                        if map_suivante >= 30:
                            a = randint(1, 4)
                            if a == 1 and xx < 9 and self.map_générale[yy][xx+1] == 0:
                                self.map_générale[yy][xx+1] = self.map_number["Montagne"]
                            elif a == 2 and xx > 0 and self.map_générale[yy][xx-1] == 0:
                                self.map_générale[yy][xx-1] = self.map_number["Montagne"]
                            elif a == 3 and yy < 9 and self.map_générale[yy+1][xx] == 0:
                                self.map_générale[yy+1][xx] = self.map_number["Montagne"]
                            elif a == 4 and yy > 0 and self.map_générale[yy-1][xx] == 0:
                                self.map_générale[yy-1][xx] = self.map_number["Montagne"]
        if iteration >= max_interations:
            #print("Arrêt: itérations max atteintes, la carte peut rester incomplète.")
            pass
        
        
        map_générale = ""
        for ligne in self.map_générale:
            map_générale += str(ligne) + "\n"
        print(map_générale)

        #print(f"Le joueur a été spawné en {self.y}, {self.x}")
        self.current_location = (self.y, self.x)

    def valeur_vers_nom(self, valeur):
        return self.number_to_map.get(valeur, None)

    def _strip_ansi(self, s):
        """Retire les séquences ANSI pour calculer la longueur visible d'une chaîne."""
        if not isinstance(s, str):
            s = str(s)
        return re.sub(r'\x1b\[[0-9;]*m', '', s)

    def afficher_map_inventaire(self, show_names=True, max_cell_width=10, color=True, empty_name="Inconnu"):
        """
        Affiche la grille en console avec les noms des zones (ou symboles).
        - show_names: True = afficher le nom complet (ou tronqué) de chaque zone.
        - max_cell_width: largeur max d'une cellule (utile pour garder un rectangle).
        - use_bold: True = mettre en gras la cellule du joueur.
        - empty_name: nom affiché pour 0/non-généré.
        """
        color_start = "\033[1;34m" if color else ""
        color_end = "\033[0m" if color else ""

        # Construire la matrice de chaînes (noms ou symboles)
        matrix = []
        for r, row in enumerate(self.map_inventaire):
            row_cells = []
            for c, cell in enumerate(row):
                # récupérer le nom à partir de map_générale si demandé
                if show_names:
                    if self.map_inventaire[r][c] == empty_name:
                        val = empty_name
                    else:
                        val = self.valeur_vers_nom(self.map_générale[r][c])
                else:
                    # symbole compact : '.' pour vide, 'X' pour autre
                    if self.map_générale[r][c] == 0:
                        val = "."
                    else:
                        val = "X"
                # si joueur sur la case, entoure de gras (si actif)
                if (r, c) == self.current_location:
                    val = f"{color_start}{val}{color_end}"
                row_cells.append(str(val))
            matrix.append(row_cells)

        # calculer la largeur affichable maximale (après suppression de codes ANSI)
        maxw = 0
        for row in matrix:
            for s in row:
                vis_len = len(self._strip_ansi(s))
                if vis_len > maxw:
                    maxw = vis_len
        # respecter la taille max (pour tronquer)
        if maxw > max_cell_width:
            maxw = max_cell_width
        if maxw < 1:
            maxw = 1

        # tronquer si nécessaire et aligner chaque cellule
        for row in matrix:
            printed_row = []
            for s in row:
                raw = self._strip_ansi(s)
                if len(raw) > maxw:
                    # tronquer proprement et éventuellement ajouter '…'
                    truncated = raw[:maxw - 1] + "…"
                    # reconstruire avec codes ANSI si s contient des codes
                    if s != raw:  # contient ANSI
                        # reconserver le gras si présent
                        if s.startswith("\033[1m") and s.endswith("\033[0m"):
                            s = f"\033[1m{truncated}\033[0m"
                        else:
                            s = truncated
                    else:
                        s = truncated
                # calculer padding et ajouter
                pad_len = maxw - len(self._strip_ansi(s))
                printed_row.append(s + " " * pad_len)
            print(" | ".join(printed_row))

    def créer_map(self):
        self.générer_zone()
        liste_montagne = []
        liste_forêt = []
        liste_plaine = []
        for i in range(randint(3,5)):
            x = randint(0,9)
            y = randint(0,9)
            self.map_générale[x][y] = self.map_number["Village"]      #Place un village
        a = randint(1, 4)
        if a == 1 and x - 1 >= 0:
            x -= 1
            self.map_générale[x][y] = self.map_number["Château"]
        if a == 2 and x + 1 <= 9:
            x += 1
            self.map_générale[x][y] = self.map_number["Château"]
        if a == 3 and y - 1 >= 0:
            y -= 1
            self.map_générale[x][y] = self.map_number["Château"]
        if a == 4 and y + 1 <= 9:
            y += 1
            self.map_générale[x][y] = self.map_number["Château"]
        self.x = x
        self.y = y
        self.current_location = (self.x, self.y)
        for i in range(10):
            for j in range(10):
                if self.map_générale[i][j] == self.map_number["Montagne"]:
                    liste_montagne.append((i, j))
                if self.map_générale[i][j] == self.map_number["Forêt"]:
                    liste_forêt.append((i, j))
        for i in range(randint(3,4)):
            b = randint(0, len(liste_montagne) - 1)
            self.map_générale[liste_montagne[b][0]][liste_montagne[b][1]] = self.map_number["Caverne"]      #Place une cavernee sur un emplacement de montagne
            liste_montagne.pop(b)
        c = randint(0, len(liste_montagne) - 1)
        self.map_générale[liste_montagne[c][0]][liste_montagne[c][1]] = self.map_number["Lac"]      #Place un lac sur un emplacement de montagne
        c = randint(0, len(liste_forêt) - 1)
        self.map_générale[liste_forêt[c][0]][liste_forêt[c][1]] = self.map_number["Lac"]      #Place un lac sur un emplacement de forêt
        for k in range(10):
            for l in range(10):
                if self.map_générale[k][l] == 0:
                    liste_plaine.append((k, l))
        for coord in liste_plaine:
            self.map_générale[coord[0]][coord[1]] = self.map_number["Plaine"]

        map_générale = ""
        for ligne in self.map_générale:
            map_générale += str(ligne) + "\n"
        print(map_générale)

    def générer_zone(self):
        for map in ("Forêt", "Montagne", "Marais"):
            for i in range(2):
                taille = randint(5, 9)
                x = randint(0,9)
                y = randint(0,9)
                if self.map_générale[x][y] == 0:
                    self.map_générale[x][y] = self.map_number[map]
                    for i in range(taille):
                        a = randint(1, 4)
                        if a == 1 and x - 1 >= 0:
                            x -= 1
                            if self.map_générale[x][y] == self.map_number[map]:
                                while self.map_générale[x][y] == self.map_number[map] and x - 1 > 0:
                                    x -= 1
                                self.map_générale[x][y] = self.map_number[map]
                            else:
                                self.map_générale[x][y] = self.map_number[map]
                        elif x - 1 <= 0:
                            x = 0
                            while self.map_générale[x][y] == self.map_number[map] and x + 1 < 9:
                                x += 1
                            self.map_générale[x][y] = self.map_number[map]
                        if a == 2 and x + 1 <= 9:
                            x += 1
                            if self.map_générale[x][y] == self.map_number[map]:
                                while self.map_générale[x][y] == self.map_number[map] and x + 1 < 9:
                                    x += 1
                                self.map_générale[x][y] = self.map_number[map]
                            else:
                                self.map_générale[x][y] = self.map_number[map]
                        elif x + 1 >= 9:
                            x = 9
                            while self.map_générale[x][y] == self.map_number[map] and x - 1 > 0:
                                x -= 1
                            self.map_générale[x][y] = self.map_number[map]
                        if a == 3 and y - 1 >= 0:
                            y -= 1
                            if self.map_générale[x][y] == self.map_number[map]:
                                while self.map_générale[x][y] == self.map_number[map] and y - 1 > 0:
                                    y -= 1
                                self.map_générale[x][y] = self.map_number[map]
                            else:
                                self.map_générale[x][y] = self.map_number[map]
                        elif y - 1 <= 0:
                            y = 0
                            while self.map_générale[x][y] == self.map_number[map] and y + 1 < 9:
                                y += 1
                            self.map_générale[x][y] = self.map_number[map]
                        if a == 4 and y + 1 <= 9:
                            y += 1
                            if self.map_générale[x][y] == self.map_number[map]:
                                while self.map_générale[x][y] == self.map_number[map] and y + 1 < 9:
                                    y += 1
                                self.map_générale[x][y] = self.map_number[map]
                            else:
                                self.map_générale[x][y] = self.map_number[map]
                        elif y + 1 >= 9:
                            y = 9
                            while self.map_générale[x][y] == self.map_number[map] and y - 1 > 0:
                                y -= 1
                            self.map_générale[x][y] = self.map_number[map]