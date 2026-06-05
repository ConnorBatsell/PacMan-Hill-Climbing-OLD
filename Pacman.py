import pygame

import Game


class Pacman:
    def __init__(self):
        pygame.init()
        self.game = Game.Game()

    def run(self):
        self.game.run()


pacman = Pacman()
pacman.run()
