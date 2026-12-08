from entities.game_object import GameObject
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
class Bullet(GameObject):
    def __init__(self, x, y, direction):
        super().__init__(x, y, "pocisk1.png")
        self.speed = 10
        self.direction = direction
        self.active = True
    def update(self):
        if self.direction == "UP":
            self.y -= self.speed
        elif self.direction == "DOWN":
            self.y += self.speed
        elif self.direction == "LEFT":
            self.x -= self.speed
        elif self.direction == "RIGHT":
            self.x += self.speed
        self.hitbox.x = self.x
        self.hitbox.y = self.y
        if self.x > SCREEN_WIDTH or self.x < 0 or self.y > SCREEN_HEIGHT or self.y < 0:
            self.active = False