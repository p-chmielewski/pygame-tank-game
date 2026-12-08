import pygame



class PowerUp:
    def __init__(self, x, y, powerup_type):
        self.x = x
        self.y = y
        self.type = powerup_type
        self.hitbox = pygame.Rect(x, y, 20, 20)
        if self.type  == "HEAL":
            self.image = pygame.image.load("heal.png")
        elif self.type == "SHIELD":
            self.image = pygame.image.load("shield.png")
        elif self.type == "SPEED":
            self.image = pygame.image.load("speed.png")
        elif self.type == "R_FIRE":
            self.image = pygame.image.load("rapid_fire.png")
        elif self.type == "BOMB":
            self.image = pygame.image.load("bomb.png")

    def draw(self, display):
        display.blit(self.image, (self.x, self.y))
