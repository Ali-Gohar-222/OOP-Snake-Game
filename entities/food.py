# ===== entities/food.py =====
import pygame
import random
from abc import ABC, abstractmethod
from utils.constants import *

class Food(ABC):
    """Factory Method - Product"""
    def __init__(self, x, y):
        self.position = (x, y)
        self.points = 10
    
    @abstractmethod
    def render(self, screen):
        pass


class NormalFood(Food):
    """Factory Method - Concrete Product"""
    def __init__(self, x, y):
        super().__init__(x, y)
        self.points = 10
    
    def render(self, screen):
        x, y = self.position
        rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
        pygame.draw.rect(screen, RED, rect)


class BonusFood(Food):
    """Factory Method - Concrete Product"""
    def __init__(self, x, y):
        super().__init__(x, y)
        self.points = 50
    
    def render(self, screen):
        x, y = self.position
        rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
        pygame.draw.rect(screen, YELLOW, rect)


class FoodFactory:
    """Factory Method - Creator"""
    def create_food(self):
        x = random.randint(0, WINDOW_WIDTH // GRID_SIZE - 1)
        y = random.randint(0, WINDOW_HEIGHT // GRID_SIZE - 1)
        
        if random.random() < 0.2:
            return BonusFood(x, y)
        else:
            return NormalFood(x, y)