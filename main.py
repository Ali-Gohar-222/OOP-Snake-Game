import pygame
from core.game import Game

def main():
    game = Game.get_instance()
    game.run()

if __name__ == "__main__":
    main()