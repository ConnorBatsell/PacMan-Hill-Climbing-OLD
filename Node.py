import pygame
from pygame.math import Vector2

GRID_SIZE = 21  # Assuming GRID_SIZE is the size of each tile in the game

class Node:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.vector = Vector2(x, y)
        self.up = None
        self.right = None
        self.down = None
        self.left = None
        self.teleport = False
        self.parent = None

    def set_neighbors(self, neighbors_list):
        self.up, self.right, self.down, self.left = neighbors_list

    def lerp(self, node):
        return node.vector - self.vector

    def grid_position(self):
        return self.x * GRID_SIZE, self.y * GRID_SIZE

    def position(self):
        return self.x, self.y

class NodeMap:
    def __init__(self, game_grid):
        self.grid = game_grid
        self.nodes = [[Node(x, y) for x in range(len(game_grid[0]))] for y in range(len(game_grid))]
        self.node_list = []
        self.create_nodes(game_grid)
        self.assign_neighbors(game_grid)

    def create_nodes(self, game_grid):
        for y, row in enumerate(game_grid):
            for x, cell in enumerate(row):
                if cell == 0:  # 0 represents a walkable path
                    node = Node(x, y)
                    self.node_list.append(node)

    def node_at(self, x, y):
        for node in self.node_list:
            if node.position() == (x, y):
                return node

    def assign_neighbors(self, game_grid):
        for y, row in enumerate(game_grid):
            for x, cell in enumerate(row):
                if cell == 0:
                    current_node = self.node_at(x, y)
                    if y > 0 and game_grid[y - 1][x] == 0:
                        current_node.up = self.node_at(x, y - 1)
                    if y < len(game_grid) - 1 and game_grid[y + 1][x] == 0:
                        current_node.down = self.node_at(x, y + 1)
                    if x > 0 and game_grid[y][x - 1] == 0:
                        current_node.left = self.node_at(x - 1, y)
                    if x < len(row) - 1 and game_grid[y][x + 1] == 0:
                        current_node.right = self.node_at(x + 1, y)
