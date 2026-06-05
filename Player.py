import queue
import random
import itertools
import pygame
from queue import Queue

from pygame import Vector2

GRID_SIZE = 21


class Player:
    def __init__(self, grid):
        self.grid = grid
        self.direction = (0, 0)
        self.speed = 2
        self.is_super = False
        self.super_timer = 0
        self.lives = 3
        self.starting_pos = (15, 17)
        self.grid_pos = self.starting_pos
        self.rect = pygame.Rect(self.grid_pos[0] * GRID_SIZE, self.grid_pos[1] * GRID_SIZE, GRID_SIZE - 5,
                                GRID_SIZE - 5)
        self.pathCost = queue.PriorityQueue(10)
        self.targetOrder = []
        self.pathCost = queue.PriorityQueue(10)
        self.path_index = 0  # index in the best path
        self.moving_path = None
        self.current_target = None

    def hillClimbing(self, pellet_locations):
        # Initial ordering based on distance from Pacman's origin
        pellet_locations.sort(key=lambda p: self.distance(self.grid_pos, p))
        best_permutation = list(pellet_locations)  # start with the sorted list
        best_cost = self.calculateTotalPathCost(best_permutation)

        for _ in range(100):  # 100 iterations, can be adjusted
            # Get neighboring solutions
            neighbors = self.generateNeighbors(best_permutation)

            # Evaluate neighbors
            for perm in neighbors:
                current_cost = self.calculateTotalPathCost(perm)
                if current_cost < best_cost:
                    best_cost = current_cost
                    best_permutation = perm

        self.targetOrder = best_permutation
        print("Optimal path:", best_permutation, "with cost:", best_cost)

    def generateNeighbors(self, current_permutation):
        # Generate neighboring solutions by slightly permutating the list
        neighbors = []
        for _ in range(10):  # Generate 20 neighbors, can be adjusted
            neighbor = list(current_permutation)
            idx1, idx2 = random.sample(range(len(neighbor)), 2)  # Randomly select two indices
            neighbor[idx1], neighbor[idx2] = neighbor[idx2], neighbor[idx1]  # Swap them
            neighbors.append(neighbor)
        return neighbors

    def distance(self, pos1, pos2):
        return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

    def calculateTotalPathCost(self, permutation):
        current_location = self.grid_pos
        total_cost = 0
        for pellet in permutation:
            path = self.BFS(current_location, pellet)
            total_cost += len(path) if path else float('inf')
            current_location = pellet
        return total_cost

    def hitbox(self):
        # Define the hitbox for collision detection
        return pygame.Rect((self.grid_pos[0] * GRID_SIZE, self.grid_pos[1] * GRID_SIZE),(GRID_SIZE, GRID_SIZE))

    def BFS(self, source, target):
        # Breadth-first search algorithm to find shortest path
        # Initialize the queue with the source position
        queue = Queue()
        queue.put(source)

        # Dictionary to store parent of each node, used to reconstruct path later
        parent = {}
        parent[source] = None

        # Continue until all possible positions are explored
        while not queue.empty():
            curr = queue.get()
            # If the current position is the target, reconstruct and return the path
            if curr == target:
                return self.getPath(parent, curr)
            # Explore neighbors of the current position
            for neighbor in self.get_neighbors(curr):
                # If the neighbor hasn't been visited yet, mark its parent and enqueue it
                if neighbor not in parent:
                    parent[neighbor] = curr
                    queue.put(neighbor)

    def getPath(self, parent_dict, target):
        # Retrieve path from BFS result
        sol = []
        curr = target
        while curr is not None:
            sol.insert(0, curr)  # add to the front of the list
            curr = parent_dict.get(curr)
        return sol

    def get_neighbors(self, position):
        # Get walkable neighbors of a given position
        x, y = position
        neighbors = []

        # Check the four possible directions
        if self.is_walkable(x, y - 1):  # UP
            neighbors.append((x, y - 1))
        if self.is_walkable(x + 1, y):  # RIGHT
            neighbors.append((x + 1, y))
        if self.is_walkable(x, y + 1):  # DOWN
            neighbors.append((x, y + 1))
        if self.is_walkable(x - 1, y):  # LEFT
            neighbors.append((x - 1, y))

        return neighbors

    def is_walkable(self, x, y):
        # Check if a tile is walkable (not a wall)
        return self.grid[y][x] != 1

    def get_next_move(self, path):
        # Determine the next move based on the path
        if not path or len(path) < 2:
            return None
        current = path[0]
        next_node = path[1]
        if next_node[1] < current[1]:
            return "UP"
        elif next_node[0] > current[0]:
            return "RIGHT"
        elif next_node[1] > current[1]:
            return "DOWN"
        elif next_node[0] < current[0]:
            return "LEFT"

    def followOptimalPath(self):
        # If we don't have a path or we've reached the end, do nothing
        if not self.targetOrder or self.path_index > len(self.targetOrder):
            return

        # Update the current target if it's been reached or if there isn't one yet
        if self.grid_pos == self.current_target or self.current_target is None:
            if self.path_index < len(self.targetOrder):  # Add this check
                self.current_target = self.targetOrder[self.path_index]
                self.path_index += 1
            self.moving_path = self.BFS(self.grid_pos, self.current_target)
            if not self.moving_path or len(self.moving_path) < 1:
                return

        # Get next move from the path
        next_move = self.get_next_move(self.moving_path)

        if next_move == "UP":
            self.direction = (0, -1)
        elif next_move == "RIGHT":
            self.direction = (1, 0)
        elif next_move == "DOWN":
            self.direction = (0, 1)
        elif next_move == "LEFT":
            self.direction = (-1, 0)

        # Update Pacman's position
        self.grid_pos = (self.grid_pos[0] + self.direction[0], self.grid_pos[1] + self.direction[1])

        # Remove the step we just took from the moving path
        if(len(self.moving_path)>0):
            self.moving_path.pop(0)

    def draw(self, screen):
        self.followOptimalPath()  # Update Pacman's position

        # Draw Pacman at the new position
        screen_x = self.grid_pos[0] * GRID_SIZE
        screen_y = self.grid_pos[1] * GRID_SIZE
        circle_surface = pygame.Surface((GRID_SIZE, GRID_SIZE), pygame.SRCALPHA)
        pygame.draw.circle(circle_surface, (255, 255, 0), (GRID_SIZE // 2, GRID_SIZE // 2), GRID_SIZE // 2 - 2)
        screen.blit(circle_surface, (screen_x, screen_y))
