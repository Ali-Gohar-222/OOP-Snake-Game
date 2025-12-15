# ===== core/state.py =====
import pygame
from abc import ABC, abstractmethod
from utils.constants import *

class GameState(ABC):
    def __init__(self, game):
        self.game = game
    
    @abstractmethod
    def handle_input(self):
        pass
    
    @abstractmethod
    def update(self):
        pass
    
    @abstractmethod
    def render(self, screen):
        pass


class MainMenuState(GameState):
    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.game.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.game.change_state(PlayingState(self.game))
    
    def update(self):
        pass
    
    def render(self, screen):
        screen.fill(BLACK)
        font = pygame.font.Font(None, 74)
        title = font.render("SNAKE GAME", True, GREEN)
        screen.blit(title, (WINDOW_WIDTH//2 - title.get_width()//2, 200))
        
        font_small = pygame.font.Font(None, 36)
        instruction = font_small.render("Press SPACE to Start", True, WHITE)
        screen.blit(instruction, (WINDOW_WIDTH//2 - instruction.get_width()//2, 350))


class PlayingState(GameState):
    def __init__(self, game):
        super().__init__(game)
        from entities.snake import Snake
        from entities.food import FoodFactory
        from observers.score import ScoreObserver
        from core.command import CommandInvoker
        
        self.snake = Snake(WINDOW_WIDTH // (2 * GRID_SIZE), WINDOW_HEIGHT // (2 * GRID_SIZE))
        self.food_factory = FoodFactory()
        self.food = self.food_factory.create_food()
        self.score_observer = ScoreObserver()
        self.snake.attach(self.score_observer)
        self.command_invoker = CommandInvoker(self.snake, self)
    
    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.game.quit()
            if event.type == pygame.KEYDOWN:
                self.command_invoker.handle_key(event.key)
    
    def update(self):
        self.snake.move()
        
        head_x, head_y = self.snake.get_head_position()
        
        head_x = head_x % (WINDOW_WIDTH // GRID_SIZE)
        head_y = head_y % (WINDOW_HEIGHT // GRID_SIZE)
        self.snake.segments[0].x = head_x
        self.snake.segments[0].y = head_y
        
        if self.snake.collides_with_self():
            self.game.change_state(GameOverState(self.game, self.score_observer.score))
            return
        
        if (head_x, head_y) == self.food.position:
            self.snake.grow()
            self.snake.notify_food_eaten(self.food.points)
            self.food = self.food_factory.create_food()
    
    def render(self, screen):
        screen.fill(BLACK)
        self.snake.render(screen)
        self.food.render(screen)
        
        font = pygame.font.Font(None, 36)
        score_text = font.render(f"Score: {self.score_observer.score}", True, WHITE)
        screen.blit(score_text, (10, 10))


class PausedState(GameState):
    def __init__(self, game, playing_state):
        super().__init__(game)
        self.playing_state = playing_state
    
    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.game.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    self.game.change_state(self.playing_state)
    
    def update(self):
        pass
    
    def render(self, screen):
        self.playing_state.render(screen)
        
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        font = pygame.font.Font(None, 74)
        paused_text = font.render("PAUSED", True, YELLOW)
        screen.blit(paused_text, (WINDOW_WIDTH//2 - paused_text.get_width()//2, WINDOW_HEIGHT//2 - 50))
        
        font_small = pygame.font.Font(None, 36)
        instruction = font_small.render("Press P to Resume", True, WHITE)
        screen.blit(instruction, (WINDOW_WIDTH//2 - instruction.get_width()//2, WINDOW_HEIGHT//2 + 20))


class GameOverState(GameState):
    def __init__(self, game, final_score):
        super().__init__(game)
        self.final_score = final_score
    
    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.game.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.game.change_state(PlayingState(self.game))
                elif event.key == pygame.K_ESCAPE:
                    self.game.change_state(MainMenuState(self.game))
    
    def update(self):
        pass
    
    def render(self, screen):
        screen.fill(BLACK)
        
        font = pygame.font.Font(None, 74)
        game_over = font.render("GAME OVER", True, RED)
        screen.blit(game_over, (WINDOW_WIDTH//2 - game_over.get_width()//2, 200))
        
        font_medium = pygame.font.Font(None, 48)
        score_text = font_medium.render(f"Final Score: {self.final_score}", True, WHITE)
        screen.blit(score_text, (WINDOW_WIDTH//2 - score_text.get_width()//2, 300))
        
        font_small = pygame.font.Font(None, 36)
        restart = font_small.render("SPACE - Restart", True, GREEN)
        menu = font_small.render("ESC - Menu", True, GREEN)
        screen.blit(restart, (WINDOW_WIDTH//2 - restart.get_width()//2, 400))
        screen.blit(menu, (WINDOW_WIDTH//2 - menu.get_width()//2, 450))