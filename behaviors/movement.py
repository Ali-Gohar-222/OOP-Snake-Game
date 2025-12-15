
from abc import ABC, abstractmethod

class MovementStrategy(ABC):
    @abstractmethod
    def move(self, head_x, head_y, direction):
        pass


class NormalMovement(MovementStrategy):
    def move(self, head_x, head_y, direction):
        dx, dy = direction
        return head_x + dx, head_y + dy


class ReverseMovement(MovementStrategy):
    def move(self, head_x, head_y, direction):
        dx, dy = direction
        return head_x - dx, head_y - dy