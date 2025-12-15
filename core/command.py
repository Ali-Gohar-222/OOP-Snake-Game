# ===== core/command.py =====
from abc import ABC, abstractmethod
import pygame
from utils.constants import *

class Command(ABC):
    @abstractmethod
    def execute(self):
        pass


class MoveUpCommand(Command):
    def __init__(self, snake):
        self.snake = snake
    
    def execute(self):
        if self.snake.direction != DOWN:
            self.snake.set_direction(UP)


class MoveDownCommand(Command):
    def __init__(self, snake):
        self.snake = snake
    
    def execute(self):
        if self.snake.direction != UP:
            self.snake.set_direction(DOWN)


class MoveLeftCommand(Command):
    def __init__(self, snake):
        self.snake = snake
    
    def execute(self):
        if self.snake.direction != RIGHT:
            self.snake.set_direction(LEFT)


class MoveRightCommand(Command):
    def __init__(self, snake):
        self.snake = snake
    
    def execute(self):
        if self.snake.direction != LEFT:
            self.snake.set_direction(RIGHT)


class PauseCommand(Command):
    def __init__(self, game, playing_state):
        self.game = game
        self.playing_state = playing_state
    
    def execute(self):
        from core.state import PausedState
        self.game.change_state(PausedState(self.game, self.playing_state))


class CommandInvoker:
    def __init__(self, snake, playing_state):
        self.commands = {
            pygame.K_UP: MoveUpCommand(snake),
            pygame.K_DOWN: MoveDownCommand(snake),
            pygame.K_LEFT: MoveLeftCommand(snake),
            pygame.K_RIGHT: MoveRightCommand(snake),
            pygame.K_w: MoveUpCommand(snake),
            pygame.K_s: MoveDownCommand(snake),
            pygame.K_a: MoveLeftCommand(snake),
            pygame.K_d: MoveRightCommand(snake),
            pygame.K_p: PauseCommand(playing_state.game, playing_state)
        }
    
    def handle_key(self, key):
        if key in self.commands:
            self.commands[key].execute()