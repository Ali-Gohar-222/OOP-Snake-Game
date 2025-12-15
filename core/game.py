import pygame
from utils.constants import *

class Game:
    """Singleton Pattern"""
    _instance = None
    
    @staticmethod
    def get_instance():
        if Game._instance is None:
            Game._instance = Game()
        return Game._instance
    
    def __init__(self):
        if Game._instance is not None:
            raise Exception("Singleton violation")
        
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Snake - Design Patterns")
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = None
    
    def change_state(self, new_state):
        self.state = new_state
    
    def run(self):
        from core.state import MainMenuState
        self.state = MainMenuState(self)
        
        while self.running:
            self.state.handle_input()
            self.state.update()
            self.state.render(self.screen)
            pygame.display.flip()
            self.clock.tick(FPS)
        
        pygame.quit()
    
    def quit(self):
        self.running = False