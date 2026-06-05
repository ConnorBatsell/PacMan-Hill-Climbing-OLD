import pygame

GRID_SIZE = 21

class Wall:
    def __init__(self, grid_x, grid_y):
        self.grid_pos = (grid_x, grid_y)
        self.rect = pygame.Rect(grid_x * GRID_SIZE, grid_y * GRID_SIZE, GRID_SIZE, GRID_SIZE)

    def draw(self, screen):
        pygame.draw.rect(screen, (55,118,171), self.rect)
