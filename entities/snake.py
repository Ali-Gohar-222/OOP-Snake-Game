# ===== entities/snake.py =====
import pygame
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.constants import *
from behaviors.movement import NormalMovement

class SnakeSegment:
    """Composite Pattern - Component"""
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def get_position(self):
        return (self.x, self.y)
    
    def render(self, screen, is_head=False, prev_seg=None, next_seg=None):
        x_pixel = self.x * GRID_SIZE
        y_pixel = self.y * GRID_SIZE
        
        base_green = (45, 150, 45)
        dark_green = (30, 100, 30)
        light_green = (60, 180, 60)
        yellow_belly = (200, 200, 100)
        
        if is_head:
            pygame.draw.ellipse(screen, base_green, 
                               (x_pixel, y_pixel, GRID_SIZE, GRID_SIZE))
            
            pygame.draw.ellipse(screen, dark_green, 
                               (x_pixel + 2, y_pixel + 2, GRID_SIZE - 4, GRID_SIZE - 4))
            
            direction = RIGHT
            if prev_seg:
                dx = self.x - prev_seg.x
                dy = self.y - prev_seg.y
                if dx > 0: direction = RIGHT
                elif dx < 0: direction = LEFT
                elif dy > 0: direction = DOWN
                else: direction = UP
            
            if direction == RIGHT:
                eye1_pos = (x_pixel + GRID_SIZE - 6, y_pixel + 5)
                eye2_pos = (x_pixel + GRID_SIZE - 6, y_pixel + GRID_SIZE - 5)
                tongue_start = (x_pixel + GRID_SIZE, y_pixel + GRID_SIZE//2)
                tongue_end1 = (x_pixel + GRID_SIZE + 8, y_pixel + GRID_SIZE//2 - 4)
                tongue_end2 = (x_pixel + GRID_SIZE + 8, y_pixel + GRID_SIZE//2 + 4)
            elif direction == LEFT:
                eye1_pos = (x_pixel + 6, y_pixel + 5)
                eye2_pos = (x_pixel + 6, y_pixel + GRID_SIZE - 5)
                tongue_start = (x_pixel, y_pixel + GRID_SIZE//2)
                tongue_end1 = (x_pixel - 8, y_pixel + GRID_SIZE//2 - 4)
                tongue_end2 = (x_pixel - 8, y_pixel + GRID_SIZE//2 + 4)
            elif direction == DOWN:
                eye1_pos = (x_pixel + 5, y_pixel + GRID_SIZE - 6)
                eye2_pos = (x_pixel + GRID_SIZE - 5, y_pixel + GRID_SIZE - 6)
                tongue_start = (x_pixel + GRID_SIZE//2, y_pixel + GRID_SIZE)
                tongue_end1 = (x_pixel + GRID_SIZE//2 - 4, y_pixel + GRID_SIZE + 8)
                tongue_end2 = (x_pixel + GRID_SIZE//2 + 4, y_pixel + GRID_SIZE + 8)
            else:
                eye1_pos = (x_pixel + 5, y_pixel + 6)
                eye2_pos = (x_pixel + GRID_SIZE - 5, y_pixel + 6)
                tongue_start = (x_pixel + GRID_SIZE//2, y_pixel)
                tongue_end1 = (x_pixel + GRID_SIZE//2 - 4, y_pixel - 8)
                tongue_end2 = (x_pixel + GRID_SIZE//2 + 4, y_pixel - 8)
            
            pygame.draw.circle(screen, (255, 255, 255), eye1_pos, 4)
            pygame.draw.circle(screen, (255, 255, 255), eye2_pos, 4)
            pygame.draw.circle(screen, (0, 0, 0), eye1_pos, 2)
            pygame.draw.circle(screen, (0, 0, 0), eye2_pos, 2)
            
        else:
            pygame.draw.ellipse(screen, base_green, 
                               (x_pixel, y_pixel, GRID_SIZE, GRID_SIZE))
            
            pygame.draw.ellipse(screen, yellow_belly, 
                               (x_pixel + 4, y_pixel + 4, GRID_SIZE - 8, GRID_SIZE - 8))
            
            scale_size = 3
            for i in range(0, GRID_SIZE, 6):
                for j in range(0, GRID_SIZE, 6):
                    pygame.draw.circle(screen, dark_green, 
                                     (x_pixel + i + 3, y_pixel + j + 3), scale_size)
            
            highlight_offset = 2
            pygame.draw.arc(screen, light_green, 
                          (x_pixel + highlight_offset, y_pixel + highlight_offset, 
                           GRID_SIZE//2, GRID_SIZE//2), 0.5, 2.5, 2)
            
            if prev_seg and next_seg:
                if prev_seg.x == self.x and next_seg.x == self.x:
                    connector = pygame.Rect(x_pixel + 2, y_pixel, GRID_SIZE - 4, GRID_SIZE)
                    pygame.draw.rect(screen, base_green, connector)
                    pygame.draw.rect(screen, yellow_belly, 
                                   (x_pixel + 6, y_pixel, GRID_SIZE - 12, GRID_SIZE))
                elif prev_seg.y == self.y and next_seg.y == self.y:
                    connector = pygame.Rect(x_pixel, y_pixel + 2, GRID_SIZE, GRID_SIZE - 4)
                    pygame.draw.rect(screen, base_green, connector)
                    pygame.draw.rect(screen, yellow_belly, 
                                   (x_pixel, y_pixel + 6, GRID_SIZE, GRID_SIZE - 12))


class Snake:
    """Composite Pattern - Composite + Observer Subject + Strategy Context"""
    def __init__(self, x, y):
        self.segments = [SnakeSegment(x, y)]
        self.direction = RIGHT
        self.movement_strategy = NormalMovement()
        self.observers = []
        self.grow_pending = False
    
    def attach(self, observer):
        self.observers.append(observer)
    
    def detach(self, observer):
        self.observers.remove(observer)
    
    def notify_food_eaten(self, points):
        for observer in self.observers:
            observer.update(points)
    
    def set_direction(self, direction):
        self.direction = direction
    
    def set_movement_strategy(self, strategy):
        self.movement_strategy = strategy
    
    def move(self):
        head = self.segments[0]
        new_x, new_y = self.movement_strategy.move(head.x, head.y, self.direction)
        
        new_head = SnakeSegment(new_x, new_y)
        self.segments.insert(0, new_head)
        
        if not self.grow_pending:
            self.segments.pop()
        else:
            self.grow_pending = False
    
    def grow(self):
        self.grow_pending = True
    
    def get_head_position(self):
        return self.segments[0].get_position()
    
    def collides_with_self(self):
        head_pos = self.get_head_position()
        for segment in self.segments[1:]:
            if segment.get_position() == head_pos:
                return True
        return False
    
    def render(self, screen):
        for i, segment in enumerate(self.segments):
            prev_seg = self.segments[i-1] if i > 0 else None
            next_seg = self.segments[i+1] if i < len(self.segments) - 1 else None
            segment.render(screen, is_head=(i == 0), prev_seg=prev_seg, next_seg=next_seg)