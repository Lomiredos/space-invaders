import pyxel, time, random, math


class Game:

    def __init__(self):
        pyxel.init(600, 800)
        ##player##
        pyxel.mouse(True)
        self.menu = True
        self.partie_end = False
        self.x = 300
        self.y = 500
        self.speed = 10
        self.shoots = []
        self.shoot_inter = 0.2
        self.shoot_timer = time.time()
        self.damage = 1
        self.lives = 3
        self.money = 150
        ##bg##
        self.stars = []
        self.stars_timer = time.time()
        self.stars_inter = 0.01
        ##enemies##
        self.enemies = []
        self.enemies_timer = time.time() - 2
        self.enemies_inter = 4
        self.formation = {
            "0": [[-75, -1, ["1"], []], [0, 0, ["6"], []], [+75, +1, ["1"], []], [-50, -60, [], ["1", "6"]],
                  [+50, -60, [], ["1", "6"]], [0, -130, [], ["1", "6"]]],
            "1": [[0, 0, [], ["1", "6"]], [-75, -75, [], ["1", "6"]], [75, -76, [], ["1", "6"]],
                  [0, -150, [], ["1", "6"]]],
            "2": [[-75, -1, [], ["1", "6"]], [75, 0, [], ["1", "6"]], [0, -75, [], ["1", "6"]],
                  [-75, -151, [], ["1", "6"]], [75, -150, [], ["1", "6"]]]}
        ##icon##
        self.dessins()
        self.num = {"0": self.zero, "1": self.one, "2": self.two, "3": self.three, "4": self.four, "5": self.five,
                    "6": self.six, "7": self.seven, "8": self.eight, "9": self.nine}
        self.enemie_draw = {"0": self.enemie_icon0, "1": self.enemie_icon1, "2": self.enemie_icon2,
                            "3": self.enemie_icon3, "4": self.enemie_icon4, "5": self.enemie_icon5,
                            "6": self.enemie_icon6, "7": self.enemie_icon7, "8": self.enemie_icon8}
        self.letters = {"A": self.A, "B": self.B, "C": self.C, "D": self.D, "E": self.E, "F": self.F, "G": self.G,
                        "H": self.H, 'I': self.I, "J": self.J, "K": self.K, "L": self.L, "M": self.M, "N": self.N,
                        "O": self.O, "P": self.P, "Q": self.Q, "R": self.R, "S": self.S, "T": self.T, "U": self.U,
                        "V": self.V, "W": self.W, "X": self.X, "Y": self.Y, "Z": self.Z, " ": self.space,
                        "!": self.excla_point, ":": self.dooble_point}
        ##stats end_game##
        self.enemie_killed = 0
        self.coins_earned = 0
        self.missed_shot = 0
        self.shot = 0
        self.total_time = time.time()
        ###mme calmettes##
        pyxel.run(self.update, self.draw)

    def dessins(self):

        self.heart = [[0, 8, 8, 8, 0, 0, 0, 0],
                      [8, 8, 8, 8, 8, 0, 0, 0],
                      [8, 8, 8, 8, 8, 8, 0, 0],
                      [0, 8, 8, 8, 8, 8, 8, 0],
                      [0, 0, 8, 8, 8, 8, 8, 8],
                      [0, 0, 8, 8, 8, 8, 8, 8],
                      [0, 8, 8, 8, 8, 8, 8, 0],
                      [8, 7, 8, 8, 8, 8, 0, 0],
                      [8, 7, 7, 8, 8, 0, 0, 0],
                      [0, 8, 8, 8, 0, 0, 0, 0]]

        self.icon_money = [[0, 10, 10, 10, 10, 10, 10, 0],
                           [10, 10, 9, 9, 9, 10, 10, 10],
                           [10, 10, 7, 10, 10, 9, 10, 10],
                           [10, 10, 7, 7, 7, 10, 10, 10],
                           [10, 10, 10, 10, 10, 10, 10, 10],
                           [0, 10, 10, 10, 10, 10, 10, 0], ]

        self.one = [[0, 0, 7, 0, 0],
                    [0, 7, 0, 0, 7],
                    [7, 7, 7, 7, 7],
                    [0, 0, 0, 0, 7]]

        self.two = [[0, 7, 0, 0, 7],
                    [7, 0, 0, 7, 7],
                    [7, 0, 7, 0, 7],
                    [0, 7, 0, 0, 7]]

        self.three = [[7, 0, 0, 0, 7],
                      [7, 0, 7, 0, 7],
                      [0, 7, 0, 7, 0]]

        self.four = [[0, 0, 0, 7, 0],
                     [0, 0, 7, 7, 0],
                     [0, 7, 0, 7, 0],
                     [7, 0, 7, 7, 7],
                     [0, 0, 0, 7, 0]]

        self.five = [[0, 0, 0, 0, 0, 0],
                     [7, 7, 7, 0, 0, 0],
                     [7, 0, 7, 0, 7, 0],
                     [7, 0, 7, 0, 7, 0],
                     [7, 0, 0, 7, 0, 0]]

        self.six = [[0, 0, 0, 0, 0, 0],
                    [0, 0, 7, 7, 0, 0],
                    [0, 7, 0, 0, 7, 0],
                    [7, 0, 7, 0, 7, 0],
                    [0, 0, 0, 7, 0, 0]]

        self.seven = [[7, 0, 0, 0, 0],
                      [7, 0, 7, 0, 7],
                      [7, 0, 7, 7, 0],
                      [7, 7, 7, 0, 0]]

        self.eight = [[7, 7, 0, 7, 7],
                      [7, 0, 7, 0, 7],
                      [7, 0, 7, 0, 7],
                      [7, 7, 0, 7, 7]]

        self.nine = [[0, 7, 0, 0, 0],
                     [7, 0, 7, 0, 7],
                     [7, 0, 7, 0, 7],
                     [0, 7, 0, 7, 0]]

        self.zero = [[0, 7, 7, 7, 0],
                     [7, 0, 0, 0, 7],
                     [7, 0, 0, 0, 7],
                     [0, 7, 7, 7, 0]]

        self.space_ship = [[-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 3, 3, -1, 3, 3, 3, -1],
                           [-1, -1, -1, -1, -1, -1, -1, 9, 13, 3, 7, 7, 7, 13, 7, 7, -1, -1],
                           [-1, -1, -1, -1, -1, -1, -1, -1, -1, 7, 7, 7, 3, 7, 3, 7, 13, 9],
                           [-1, -1, -1, -1, -1, -1, -1, -1, -1, 3, 3, 3, 3, 3, 3, 3, 13, 9],
                           [-1, -1, -1, -1, -1, -1, -1, 3, 3, 3, 13, 13, 13, 3, 3, -1, -1, -1],
                           [-1, -1, -1, -1, -1, -1, 13, 13, 13, 13, 13, 13, 13, 13, -1, -1, -1, -1],
                           [-1, -1, -1, 13, 3, 3, 3, 3, 3, 3, 3, 3, 3, -1, -1, -1, -1, -1],
                           [-1, 3, 13, 6, 12, 5, 5, 13, 13, 13, 0, -1, -1, -1, -1, -1, -1, -1],
                           [-1, 3, 13, 6, 12, 5, 5, 13, 13, 13, 0, -1, -1, -1, -1, -1, -1, -1],
                           [-1, -1, -1, 13, 3, 3, 3, 3, 3, 3, 3, 3, 3, -1, -1, -1, -1, -1],
                           [-1, -1, -1, -1, -1, -1, 13, 13, 13, 13, 13, 13, 13, 13, -1, -1, -1, -1],
                           [-1, -1, -1, -1, -1, -1, -1, 3, 3, 3, 13, 13, 13, 3, 3, -1, -1, -1],
                           [-1, -1, -1, -1, -1, -1, -1, -1, -1, 3, 3, 3, 3, 3, 3, 3, 13, 9],
                           [-1, -1, -1, -1, -1, -1, -1, -1, -1, 7, 7, 7, 3, 7, 3, 7, 13, 9],
                           [-1, -1, -1, -1, -1, -1, -1, 9, 13, 3, 7, 7, 7, 13, 7, 7, -1, -1],
                           [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, 3, 3, -1, 3, 3, 3, -1]]

        ##basique##
        self.enemie_icon0 = [[-1, -1, -1, 9, 9, -1, -1],
                             [9, -1, 9, 9, 9, 9, -1],
                             [-1, 9, 9, -1, 9, 9, 9],
                             [-1, -1, 9, 9, 9, 9, -1],
                             [-1, 9, 9, -1, 9, 9, 9],
                             [9, -1, 9, 9, 9, 9, -1],
                             [-1, -1, -1, 9, 9, -1, -1]]

        ##tank##
        self.enemie_icon1 = [[6, -1, 6, 6, -1, 6],
                             [-1, 6, 6, 6, 6, 6],
                             [6, 6, 6, -1, 6, 6],
                             [-1, 6, 6, 6, 6, -1],
                             [-1, 6, 6, 6, 6, -1],
                             [6, 6, 6, -1, 6, 6],
                             [-1, 6, 6, 6, 6, 6],
                             [6, -1, 6, 6, -1, 6]]

        ##basique##
        self.enemie_icon2 = [[-1, -1, -1, -1, 15, -1],
                             [15, -1, 15, 15, 15, 15],
                             [-1, 15, -1, 15, 15, -1],
                             [-1, 15, 15, 15, 15, 15],
                             [-1, 15, -1, 15, 15, -1],
                             [15, -1, 15, 15, 15, 15],
                             [-1, -1, -1, -1, 15, -1]]
        ##explosion##
        self.enemie_icon3 = [[1, -1, 1, -1, -1, -1],
                             [-1, 1, 1, 1, -1, 1],
                             [1, 1, -1, 1, 1, -1],
                             [1, 1, 1, 1, 1, -1],
                             [1, 1, -1, 1, 1, -1],
                             [-1, 1, 1, 1, -1, 1],
                             [1, -1, 1, -1, -1, -1]]

        ##cracheur##
        self.enemie_icon4 = [[-1, -1, -1, -1, 6, -1, 6],
                             [6, -1, -1, 6, 6, 6, -1],
                             [-1, 6, 6, 6, -1, 6, 6],
                             [-1, -1, -1, 6, 6, 6, 6],
                             [-1, 6, 6, 6, -1, 6, 6],
                             [6, -1, -1, 6, 6, 6, -1],
                             [-1, -1, -1, -1, 6, -1, 6]]

        ##laser##
        self.enemie_icon5 = [[8, -1, 8, 8, 8, -1, -1],
                             [-1, 8, 8, 8, 8, 8, -1],
                             [8, 8, -1, 8, 8, -1, 8],
                             [8, 8, 8, 8, 8, -1, -1],
                             [8, 8, -1, 8, 8, -1, 8],
                             [-1, 8, 8, 8, 8, 8, -1],
                             [8, -1, 8, 8, 8, -1, -1]]

        ##tank##
        self.enemie_icon6 = [[-1, -1, -1, 7, 7, -1, 7],
                             [7, -1, 7, 7, 7, 7, 7],
                             [-1, 7, 7, 7, -1, 7, 7],
                             [-1, -1, 7, 7, 7, 7, -1],
                             [-1, -1, 7, 7, 7, 7, -1],
                             [-1, 7, 7, 7, -1, 7, 7],
                             [7, -1, 7, 7, 7, 7, 7],
                             [-1, -1, -1, 7, 7, -1, 7]]

        ##bouge##
        self.enemie_icon7 = [[-1, -1, 11, 11, 11, -1, -1],
                             [11, -1, 11, -1, 11, -1, 11],
                             [-1, 11, 11, 11, 11, 11, 11],
                             [-1, 11, -1, 11, 11, -1, -1],
                             [-1, 11, 11, 11, 11, 11, 11],
                             [11, -1, 11, -1, 11, -1, 11],
                             [-1, -1, 11, 11, 11, -1, -1]]

        ##normal##
        self.enemie_icon8 = [[-1, -1, 10, 10, -1, -1, -1],
                             [-1, 10, 10, 10, 10, -1, 10],
                             [10, 10, -1, 10, 10, 10, -1],
                             [-1, 10, 10, 10, 10, -1, -1],
                             [10, 10, -1, 10, 10, 10, -1],
                             [-1, 10, 10, 10, 10, -1, 10],
                             [-1, -1, 10, 10, -1, -1, -1]]

        self.A = [[-1, 7, 7, 7, 7],
                  [7, -1, 7, -1, -1],
                  [7, -1, 7, -1, -1],
                  [-1, 7, 7, 7, 7]]

        self.B = [[7, 7, 7, 7, 7],
                  [7, -1, 7, -1, 7],
                  [7, -1, 7, -1, 7],
                  [-1, 7, 7, 7, -1]]

        self.C = [[7, 7, 7, 7, 7],
                  [7, -1, -1, -1, 7],
                  [7, -1, -1, -1, 7],
                  [7, -1, -1, -1, 7]]

        self.D = [[7, 7, 7, 7, 7],
                  [7, -1, -1, -1, 7],
                  [7, -1, -1, -1, 7],
                  [-1, 7, 7, 7, -1]]

        self.E = [[7, 7, 7, 7, 7],
                  [7, -1, 7, -1, 7],
                  [7, -1, 7, -1, 7],
                  [7, -1, -1, -1, 7]]

        self.F = [[7, 7, 7, 7, 7],
                  [7, -1, 7, -1],
                  [7, -1, 7, -1],
                  [7, -1, -1, -1]]

        self.G = [[7, 7, 7, 7, 7],
                  [7, -1, -1, -1, 7],
                  [7, -1, 7, -1, 7],
                  [7, -1, 7, 7, 7],
                  [7, -1, 7, -1, -1]]

        self.H = [[7, 7, 7, 7, 7],
                  [-1, -1, 7, -1, -1],
                  [-1, -1, 7, -1, -1],
                  [7, 7, 7, 7, 7]]

        self.I = [[7, -1, -1, -1, 7],
                  [7, -1, -1, -1, 7],
                  [7, 7, 7, 7, 7],
                  [7, -1, -1, -1, 7],
                  [7, -1, -1, -1, 7]]

        self.J = [[7, -1, -1, -1, 7],
                  [7, -1, -1, -1, 7],
                  [7, 7, 7, 7, 7],
                  [7, -1, -1, -1, -1],
                  [7, -1, -1, -1, -1]]

        self.K = [[7, 7, 7, 7, 7],
                  [-1, -1, 7, -1, -1],
                  [-1, -1, 7, 7, -1],
                  [-1, 7, -1, -1, 7]]

        self.L = [[7, 7, 7, 7, 7],
                  [-1, -1, -1, -1, 7],
                  [-1, -1, -1, -1, 7],
                  [-1, -1, -1, -1, 7]]

        self.M = [[-1, 7, 7, 7, 7],
                  [7, -1, -1, -1],
                  [-1, 7, -1, -1],
                  [-1, 7, -1, -1],
                  [7, -1, -1, -1],
                  [-1, 7, 7, 7, 7]]

        self.N = [[7, 7, 7, 7, 7],
                  [7, 7, -1, -1, -1],
                  [-1, -1, 7, -1, -1],
                  [-1, -1, -1, 7, -1],
                  [7, 7, 7, 7, 7]]

        self.O = [[-1, 7, 7, 7, -1],
                  [7, -1, -1, -1, 7],
                  [7, -1, -1, -1, 7],
                  [7, -1, -1, -1, 7],
                  [-1, 7, 7, 7, -1]]

        self.P = [[7, 7, 7, 7, 7, 7],
                  [7, -1, -1, 7],
                  [7, -1, -1, 7],
                  [7, -1, -1, 7],
                  [-1, 7, 7, -1]]

        self.Q = [[-1, 7, 7, 7, -1, -1],
                  [7, -1, -1, -1, 7, -1],
                  [7, -1, -1, -1, 7, -1],
                  [7, -1, -1, 7, 7, -1],
                  [-1, 7, 7, 7, 7, -1],
                  [-1, -1, -1, -1, -1, 7]]

        self.R = [[7, 7, 7, 7, 7],
                  [7, -1, 7, -1, -1],
                  [7, -1, 7, 7, -1],
                  [-1, 7, -1, -1, 7]]

        self.S = [[-1, 7, -1, -1, -1],
                  [7, -1, 7, -1, 7],
                  [7, -1, 7, -1, 7],
                  [7, -1, 7, -1, 7],
                  [7, -1, -1, 7, -1]]

        self.T = [[7, -1, -1, -1],
                  [7, -1, -1, -1],
                  [7, 7, 7, 7, 7],
                  [7, -1, -1, -1],
                  [7, -1, -1, -1]]
        self.U = [[7, 7, 7, 7, -1],
                  [-1, -1, -1, -1, 7],
                  [-1, -1, -1, -1, 7],
                  [7, 7, 7, 7, -1]]

        self.V = [[7, 7, -1, -1],
                  [-1, -1, 7, 7],
                  [-1, -1, -1, -1, 7],
                  [-1, -1, 7, 7],
                  [7, 7, -1, -1]]

        self.W = [[7, 7, 7, -1],
                  [-1, -1, -1, 7, 7],
                  [-1, -1, 7, -1],
                  [-1, -1, -1, 7, 7],
                  [7, 7, 7, -1]]

        self.X = [[7, -1, -1, -1, 7],
                  [-1, 7, -1, 7, -1],
                  [-1, -1, 7, -1, -1],
                  [-1, 7, -1, 7, -1],
                  [7, -1, -1, -1, 7]]

        self.Y = [[7, -1, -1, -1, 7],
                  [-1, 7, -1, 7, -1],
                  [-1, -1, 7, -1, -1],
                  [-1, 7, -1, -1, -1],
                  [7, -1, -1, -1, -1]]

        self.Z = [[7, -1, -1, -1, 7],
                  [7, -1, -1, 7, 7],
                  [7, -1, 7, -1, 7],
                  [7, 7, -1, -1, 7],
                  [7, -1, -1, -1, 7]]

        self.space = [[-1, -1, -1, -1, -1],
                      [-1, -1, -1, -1, -1],
                      [-1, -1, -1, -1, -1],
                      [-1, -1, -1, -1, -1],
                      [-1, -1, -1, -1, -1]]

        self.excla_point = [[-1, -1, -1, -1, -1],
                            [7, 7, 7, -1, 7],
                            [-1, -1, -1, -1, -1]]

        self.dooble_point = [[-1, -1, -1, -1, -1],
                             [7, -1, -1, -1, 7],
                             [-1, -1, -1, -1, -1]]

        self.box = [[7, 7, 7, 7, 7, 7, 7, 7, 7, 7],
                    [7, -1, -1, -1, -1, -1, -1, -1, -1, 7],
                    [7, -1, -1, -1, -1, -1, -1, -1, -1, 7],
                    [7, -1, -1, -1, -1, -1, -1, -1, -1, 7],
                    [7, -1, -1, -1, -1, -1, -1, -1, -1, 7],
                    [7, -1, -1, -1, -1, -1, -1, -1, -1, 7],
                    [7, -1, -1, -1, -1, -1, -1, -1, -1, 7],
                    [7, -1, -1, -1, -1, -1, -1, -1, -1, 7],
                    [7, 7, 7, 7, 7, 7, 7, 7, 7, 7]]

    def draw_box(self, x, y):
        for i in range(len(self.box)):
            for j in range(len(self.box[i])):
                if self.box[i][j] != -1:
                    pyxel.rect(x + i * 18, y + j * 4, 4, 4, 7)

    def move_up(self):
        if self.y > 0:
            self.y -= self.speed

    def move_down(self):
        if self.y < 728:
            self.y += self.speed

    def move_right(self):
        if self.x < 536:
            self.x += self.speed

    def move_left(self):
        if self.x > 0:
            self.x -= self.speed

    def move(self):
        if pyxel.btn(pyxel.KEY_Z):
            self.move_up()

        if pyxel.btn(pyxel.KEY_S):
            self.move_down()

        if pyxel.btn(pyxel.KEY_Q):
            self.move_left()

        if pyxel.btn(pyxel.KEY_D):
            self.move_right()

    def shoot(self):
        if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT) and time.time() - self.shoot_timer > self.shoot_inter:
            self.shoot_timer = time.time()
            self.shoots.append([self.x + 4, self.y + 25, 20])
            self.shoots.append([self.x + 56, self.y + 25, 20])
            self.shot += 2

    def shoots_move(self):

        try:
            x = []
            for shoot in range(len(self.shoots)):
                self.shoots[shoot][1] -= self.shoots[shoot][2]
                if self.shoots[shoot][1] <= 0:
                    x.append(shoot)
            for i in range(len(x)):
                self.missed_shot += 1
                self.shoots.pop(x[i])
        except:
            pass

    def player_draw(self):

        for i in range(len(self.space_ship)):
            for j in range(len(self.space_ship[i])):
                if self.space_ship[i][j] != -1:
                    pyxel.rect(self.x + i * 4, self.y + j * 4, 4, 4, self.space_ship[i][j])

    def shoots_draw(self):

        for shoot in range(len(self.shoots)):
            pyxel.rect(self.shoots[shoot][0], self.shoots[shoot][1], 4, 10, 9)

    def background_draw(self):
        for star in range(len(self.stars)):
            pyxel.circ(self.stars[star][0], self.stars[star][1], self.stars[star][2], 7)

    def background_gene(self):
        if time.time() - self.stars_timer > self.stars_inter:
            self.stars.append([random.randint(0, 600), -5, random.randint(0, 3), random.randint(5, 12)])

    def background_update(self):
        try:
            x = []
            for star in range(len(self.stars)):
                self.stars[star][1] += self.stars[star][3]
                if self.stars[star][0] >= 800:
                    x.append(star)
            for i in range(len(x)):
                self.stars.pop(x[i])
        except:
            pass

    def enemies_gene(self):
        if time.time() - self.enemies_timer > self.enemies_inter:

            self.enemies_timer = time.time()
            form = self.formation[str(random.randint(0, len(self.formation.keys()) - 1))]
            x = random.randint(150, 450)
            skin = str(random.randint(0, len(self.enemie_draw.keys()) - 1))
            vit = random.randint(3, 5)
            for i in range(len(form)):
                while skin in form[i][3]:
                    skin = str(random.randint(0, len(self.enemie_draw.keys()) - 1))
                if len(form[i][2]) > 0:
                    self.formation_enemie_gene(x, vit, form[i][2][random.randint(0, len(form[i][2]) - 1)], form[i])
                else:
                    self.formation_enemie_gene(x, vit, skin, form[i])

    def formation_enemie_gene(self, x, vit, skin, entity):
        if skin == "6" or skin == "1":
            self.enemies.append([x - entity[0], 0 + entity[1] - 50, random.randint(5, 10), vit, skin])

        else:
            self.enemies.append([x - entity[0], 0 + entity[1] - 50, random.randint(2, 5), vit, skin])

    def enemies_draw(self):

        for enemie in range(len(self.enemies)):
            for i in range(len(self.enemie_draw[self.enemies[enemie][4]])):
                for j in range(len(self.enemie_draw[self.enemies[enemie][4]][i])):
                    if self.enemie_draw[self.enemies[enemie][4]][i][j] != -1:
                        pyxel.rect(self.enemies[enemie][0] + i * 8, self.enemies[enemie][1] + j * 8, 8, 8,
                                   self.enemie_draw[self.enemies[enemie][4]][i][j])

    def enemies_update(self):
        try:
            x = []
            for enemie in range(len(self.enemies)):
                self.enemies[enemie][1] += self.enemies[enemie][3]
                if self.check_collide(self.enemies[enemie]):
                    self.enemies[enemie][2] -= self.damage
                    if self.enemies[enemie][2] <= 0:
                        x.append(enemie)
                        money = random.randint(1, 3)
                        self.money += money
                        self.coins_earned += money
                        self.enemie_killed += 1
                if self.enemies[enemie][1] >= 800:
                    x.append(enemie)
                    self.lives -= 1

            for i in range(len(x)):
                self.enemies.pop(x[i])
        except:
            pass

    def check_collide(self, enemie):
        x = []
        toucht = False
        for shoot in range(len(self.shoots)):
            if enemie[0] < self.shoots[shoot][0] < enemie[0] + len(self.enemie_draw[enemie[4]]) * 8 and enemie[1] < \
                    self.shoots[shoot][1] < enemie[1] + 50:
                x.append(shoot)
                toucht = True
        for i in range(len(x)):
            self.shoots.pop(x[i])
        return toucht

    def draw_icon(self):
        ##lives##
        for y in range(self.lives):
            for i in range(len(self.heart)):
                for j in range(len(self.heart[i])):
                    if self.heart[i][j] != -1:
                        pyxel.rect(i * 4 + y * 50, j * 4, 4, 4, self.heart[i][j])

    def draw_number(self, generique, number=0, x=0, k=0):
        if generique:
            str_money = list(str(self.money))
            for y in range(len(str_money)):
                for i in range(len(self.num[str_money[y]])):
                    for j in range(len(self.num[str_money[y]][i])):
                        if self.num[str_money[y]][i][j] != 0:
                            pyxel.rect(i * 4 + y * 25 + 5, j * 4 + 50, 4, 4, self.num[str_money[y]][i][j])
            for i in range(len(self.icon_money)):
                for j in range(len(self.icon_money[i])):
                    if self.icon_money[i][j] != 0:
                        pyxel.rect(i * 4 + len(str_money) * 25 + 10, j * 4 + 45, 4, 4, self.icon_money[i][j])
        else:
            str_number = list(str(number))
            for y in range(len(str_number)):
                for i in range(len(self.num[str_number[y]])):
                    for j in range(len(self.num[str_number[y]][i])):
                        if self.num[str_number[y]][i][j] != 0:
                            pyxel.rect(x + i * 4 + y * 25 + 5, k + j * 4 + 50, 4, 4, self.num[str_number[y]][i][j])

    def draw_letters(self, x, y, texte, col=7):
        texte = list(texte.upper())
        for z in range(len(texte)):
            for i in range(len(self.letters[texte[z]])):
                for j in range(len(self.letters[texte[z]][i])):
                    if self.letters[texte[z]][i][j] != -1:
                        pyxel.rect(x + i * 4 + 25 * z, y + j * 4, 4, 4, col)

    def locate_click(self):
        if pyxel.btn(pyxel.MOUSE_BUTTON_LEFT):
            if self.menu:
                if 50 < pyxel.mouse_x < 150 and 600 < pyxel.mouse_y < 620:
                    self.menu = False
                    self.shoot_timer = time.time()
                    self.enemie_killed = 0
                    self.coins_earned = 0
                    self.missed_shot = 0
                    self.shot = 0
                    self.x = 300
                    self.y = 500
                    self.total_time = time.time()

            if self.partie_end:
                if 250 < pyxel.mouse_x < 350 and 650 < pyxel.mouse_y < 670:
                    self.partie_end = False
                    self.menu = True
                    self.x = 250
                    self.y = 375
                    self.lives = 3
                    self.enemies.clear()

    def draw(self):
        pyxel.cls(0)
        if self.menu:
            self.background_draw()
            self.draw_letters(250, 100, "space")
            self.draw_letters(215, 130, "invaders")
            self.draw_letters(50, 600, "play")
            self.draw_letters(450, 600, "shop")
            self.locate_click()
            self.player_draw()
            self.shoots_draw()
            self.draw_number(True)
            self.draw_box(20, 590)
            self.draw_box(420, 590)

        if not self.menu and not self.partie_end:
            self.draw_icon()
            self.player_draw()
            self.shoots_draw()
            self.enemies_draw()
            self.background_draw()
            self.draw_number(True)
            x = math.floor(time.time() - self.total_time)
            y = math.floor((time.time() - self.total_time) / 60)
            self.draw_number(False, y, 310, -50)
            self.draw_number(False, x, 340, -50)
            self.draw_letters(330, 0, ":")

        if self.partie_end:
            self.background_draw()
            self.draw_letters(200, 100, "you lose !!", 8)
            self.draw_letters(25, 250, "enemies killed:")
            self.draw_letters(25, 300, "coins earned:")
            self.draw_letters(25, 350, "missed shot:")
            self.draw_letters(25, 400, "successful shots:")
            self.draw_number(False, self.enemie_killed, 400, 200)
            self.draw_number(False, self.coins_earned, 355, 250)
            self.draw_number(False, self.missed_shot, 350, 300)
            self.draw_number(False, abs(self.shot - self.missed_shot), 440, 350)
            self.draw_letters(250, 650, "menu")
            self.draw_box(220, 640)

    def update(self):
        if self.menu:
            self.background_gene()
            self.background_update()
            self.move()
            self.shoot()
            self.shoots_move()

        if not self.menu and not self.partie_end:
            self.background_gene()
            self.enemies_gene()
            self.move()
            self.shoot()
            self.shoots_move()
            self.enemies_update()
            self.background_update()
            if self.lives <= 0:
                self.partie_end = True

        if self.partie_end:
            self.background_gene()
            self.background_update()
            self.locate_click()


Game()
