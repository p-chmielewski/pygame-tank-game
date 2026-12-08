import pygame

from entities.tank import Tank
from entities.bullet import Bullet
import math
import random

class EnemyTank(Tank):
    def __init__(self, x, y):
        super().__init__(x, y, "czolg_wroga.png", speed = 2, hp =3)
        self.bullets = []
        self.cooldown = 0
        self.shoot_delay = 240
        self.random_move_timer = 0


    def check_collision_with_others(self, prediction_hitbox, enemies_list):
        if enemies_list is None:
            return False
        for i in enemies_list:
            if i is not self:
                if prediction_hitbox.colliderect(i.hitbox):
                    return True
        return False
    def check_collision_with_walls(self, prediction_hitbox, tiles):
        for i in tiles:
            if i.type == "BUSH" or i.type == "ICE":
                continue
            if prediction_hitbox.colliderect(i.hitbox):
                return True
        return False

    def update(self, player_x, player_y, player, other_enemies, tiles, base_x, base_y):
        distance_to_player = math.sqrt((self.x - player_x) ** 2 + (self.y - player_y) ** 2)
        distance_to_base = math.sqrt((self.x - base_x) ** 2 + (self.y - base_y) ** 2)
        if distance_to_player < distance_to_base:
            target_x = player_x
            target_y = player_y
        else:
            target_x = base_x
            target_y = base_y
        tolerancja = self.speed
        if abs(self.x - target_x) > tolerancja:
            if self.x < target_x:
                self.direction = "RIGHT"
            else:
                self.direction = "LEFT"
        else:
            if self.y < target_y:
                self.direction = "DOWN"
            else:
                self.direction = "UP"

        test_hitbox = self.hitbox.copy()
        if self.direction == "RIGHT":
            test_hitbox.x = test_hitbox.x + self.speed
        elif self.direction == "LEFT":
            test_hitbox.x = test_hitbox.x - self.speed

        kolizja = (test_hitbox.colliderect(player.hitbox)
                   or self.check_collision_with_others(test_hitbox, other_enemies)
                   or self.check_collision_with_walls(test_hitbox, tiles))
        if kolizja:
            if abs(self.y - target_y) > tolerancja:
                if self.y < target_y:
                    self.direction = "DOWN"
                else:
                    self.direction = "UP"
            else:
                if self.x < target_x:
                    self.direction = "RIGHT"
                else:
                    self.direction = "LEFT"

            test_hitbox = self.hitbox.copy()
            if self.direction == "DOWN":
                test_hitbox.y = test_hitbox.y + self.speed
            elif self.direction == "UP":
                test_hitbox.y = test_hitbox.y - self.speed

            kolizja = (test_hitbox.colliderect(player.hitbox)
                       or self.check_collision_with_others(test_hitbox, other_enemies)
                       or self.check_collision_with_walls(test_hitbox, tiles))
        if not kolizja:
            if self.direction == "RIGHT":
                self.x = self.x + self.speed
            elif self.direction == "LEFT":
                self.x = self.x - self.speed
            elif self.direction == "DOWN":
                self.y = self.y + self.speed
            elif self.direction == "UP":
                self.y = self.y - self.speed

        self.hitbox.x = self.x
        self.hitbox.y = self.y
        if self.cooldown > 0:
            self.cooldown -= 1
        if self.cooldown == 0:
            new_bullet = Bullet(self.x + self.hitbox.width // 2, self.y + self.hitbox.height // 2, self.direction)
            self.bullets.append(new_bullet)
            self.cooldown = self.shoot_delay
        for b in self.bullets:
            b.update()

        aktywne_pociski = []
        for b in self.bullets:
            if b.active:
                aktywne_pociski.append(b)
        self.bullets = aktywne_pociski
class ArmoredTank(EnemyTank):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.image = pygame.image.load("wrog_opancerzony.png")
        self.speed = 1
        self.hp = 5
class FastTank(EnemyTank):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.image = pygame.image.load("wrog_szybki.png")
        self.speed = 4
        self.hp = 2
class ShooterTank(EnemyTank):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.image = pygame.image.load("wrog_shooter.png")
        self.speed = 1
        self.hp = 3
        self.shoot_delay = 120

    def update(self, player_x, player_y, player, enemies, tiles, base_x, base_y):
        super().update(player_x, player_y, player, enemies, tiles, base_x, base_y)
        for b in self.bullets:
            b.speed = 15

