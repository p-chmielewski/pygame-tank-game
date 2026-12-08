from entities.game_object import GameObject
import pygame
class Tank(GameObject):
    def __init__(self, x, y, sprite, speed, hp):
        super().__init__(x, y, sprite)
        self.speed = speed
        self.hp = hp
        self.direction = "UP"
        self.image = pygame.image.load(f"{sprite}")
        self.image = pygame.transform.scale(self.image, (40, 40))
        self.hitbox = self.image.get_rect(topleft=(self.x, self.y))

    def draw(self, display):
        if self.direction == "UP":
            rotated_image = self.image
        elif self.direction == "LEFT":
            rotated_image = pygame.transform.rotate(self.image, 90)
        elif self.direction == "DOWN":
            rotated_image = pygame.transform.rotate(self.image, 180)
        elif self.direction == "RIGHT":
            rotated_image = pygame.transform.rotate(self.image, 270)

        display.blit(rotated_image, (self.x, self.y))