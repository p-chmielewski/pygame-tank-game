import pygame
from entities.bullet import Bullet
from entities.tank import Tank
from constants import SCREEN_WIDTH, SCREEN_HEIGHT

class PlayerTank(Tank):
    def __init__(self, x, y):
        super().__init__(x, y, "czolg_gracza.png", speed=4, hp=5)
        self.bullets = []
        self.cooldown = 0
    def update(self, tiles, enemies = None):
        keys = pygame.key.get_pressed()
        if self.cooldown > 0:
            self.cooldown -= 1
        na_lodzie = False
        for t in tiles:
            if self.hitbox.colliderect(t.hitbox) and t.type == "ICE":
                na_lodzie = True
                break
        w_ruchu = (keys[pygame.K_LEFT] or keys[pygame.K_a] or keys[pygame.K_RIGHT] or keys[pygame.K_d] or
                 keys[pygame.K_UP] or keys[pygame.K_w] or keys[pygame.K_DOWN] or keys[pygame.K_s])
        test_hitbox = self.hitbox.copy()
        tiles_do_kolizji = []
        for t in tiles:
            if t.type != "BUSH" and t.type != "ICE":
                tiles_do_kolizji.append(t)
        if (keys[pygame.K_LEFT] or keys[pygame.K_a] or (na_lodzie and not w_ruchu and self.direction == "LEFT"))and self.x > 0:
            test_hitbox = self.hitbox.copy()
            test_hitbox.x = self.x - self.speed
            if not self.check_collision_with_enemies(test_hitbox, enemies) and not self.check_collision_with_walls(test_hitbox, tiles):
                self.x -= self.speed
            self.direction = "LEFT"
        elif ((keys[pygame.K_RIGHT] or keys[pygame.K_d]) or (na_lodzie and not w_ruchu and self.direction == "RIGHT")) and self.x < SCREEN_WIDTH - self.hitbox.width:
            test_hitbox = self.hitbox.copy()
            test_hitbox.x = self.x + self.speed
            if not self.check_collision_with_enemies(test_hitbox, enemies) and not self.check_collision_with_walls(test_hitbox, tiles):
                self.x += self.speed
            self.direction = "RIGHT"
        elif (keys[pygame.K_UP] or keys[pygame.K_w] or (na_lodzie and not w_ruchu and self.direction == "UP")) and self.y > 0:
            test_hitbox = self.hitbox.copy()
            test_hitbox.y = self.y - self.speed
            if not self.check_collision_with_enemies(test_hitbox, enemies) and not self.check_collision_with_walls(test_hitbox, tiles):
                self.y -= self.speed
            self.direction = "UP"
        elif (keys[pygame.K_DOWN] or keys[pygame.K_s] or (na_lodzie and not w_ruchu and self.direction == "DOWN")) and self.y < SCREEN_HEIGHT - self.hitbox.height:
            test_hitbox = self.hitbox.copy()
            test_hitbox.y = self.y + self.speed
            if not self.check_collision_with_enemies(test_hitbox, enemies) and not self.check_collision_with_walls(test_hitbox, tiles):
                self.y += self.speed
            self.direction = "DOWN"

        if keys[pygame.K_SPACE] and self.cooldown == 0:
            bullet = Bullet(self.x + self.hitbox.width // 2, self.y + self.hitbox.height // 2, self.direction)
            self.bullets.append(bullet)
            self.cooldown = 20
        for i in self.bullets:
            i.update()
        aktywne_pociski = []
        for i in self.bullets:
            if i.active == True:
                aktywne_pociski.append(i)
        self.bullets = aktywne_pociski
        self.hitbox.x = self.x
        self.hitbox.y = self.y
    def check_collision_with_enemies(self, prediction_hitbox, enemies):
        if enemies is None:
            return False
        for i in enemies:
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

