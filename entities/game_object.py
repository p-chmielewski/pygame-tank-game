from abc import ABC, abstractmethod
import pygame
class GameObject(ABC):
    def __init__(self, x, y, sprite):
        self.x = x
        self.y = y
        self.sprite = pygame.image.load(sprite)
        self.hitbox = self.sprite.get_rect()
        self.hitbox.x = x
        self.hitbox.y = y
    @abstractmethod
    def update(self, *args, **kwargs):
        pass
    def draw(self, display):
        display.blit(self.sprite, self.hitbox)
