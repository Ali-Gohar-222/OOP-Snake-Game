# ===== observers/score.py =====
from observers.observer import Observer

class ScoreObserver(Observer):
    def __init__(self):
        self.score = 0
    
    def update(self, points):
        self.score += points