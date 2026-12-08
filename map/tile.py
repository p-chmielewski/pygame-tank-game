import pygame
class Tile:
    def __init__(self, x, y, tile_type):
        self.x = x
        self.y = y
        self.type = tile_type
        self.size = 40
        self.hitbox = pygame.Rect(self.x, self.y, self.size, self.size)
        if self.type == "BRICK":
            self.image = pygame.image.load("cegla.png")
        elif self.type == "STEEL":
            self.image = pygame.image.load("stal.png")
        elif self.type == "BUSH":
            self.image = pygame.image.load("bush.png")
        elif self.type == "WATER":
            self.image = pygame.image.load("water.png")
        elif self.type == "ICE":
            self.image = pygame.image.load("ice.png")
        elif self.type == "BASE":
            self.image = pygame.image.load("baza.png")


    def draw(self, display):
        display.blit(self.image, (self.x, self.y))

