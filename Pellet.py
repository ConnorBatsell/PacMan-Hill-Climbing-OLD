import pygame

GRID_SIZE = 21

class Pellet:
    def __init__(self, x, y):
        self.grid_pos = (x, y)
        self.rect = pygame.Rect(x*GRID_SIZE+5, y*GRID_SIZE+5, 10, 10)

    def draw(self, screen):
        pygame.draw.ellipse(screen, (255, 255, 255), self.rect)
