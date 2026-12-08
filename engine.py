import sys
import pygame
import random
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS
from entities.player_tank import PlayerTank
from entities.enemy_tank import EnemyTank, ArmoredTank, FastTank, ShooterTank
from map.tile import Tile
from entities.powerup import PowerUp
class GameEngine:
    def __init__(self):
        pygame.init()
        self.display = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Tanki")
        self.clock = pygame.time.Clock()
        self.running = True
        self.player = PlayerTank(120, 120)
        self.enemies = []
        self.spawn_timer = 0
        self.spawn = FPS * 6
        self.current_wave = 0
        self.poziomy_fal = [
            ["normal", "normal", "normal"],
            ["normal", "normal", "armored", "shooter"],
            ["armored", "armored", "shooter", "fast", "normal"]
        ]
        self.powerups = []
        self.powerup_timer = 0
        self.powerup_spawn_delay = 600
        self.czas_tarczy = 0
        self.czas_rapid_fire = 0
        self.czas_speed_boost = 0
        self.tiles = []
        self.poziomy_map = [[ # poziom 1
            [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [1, 9, 1, 0, 0, 0, 0, 2, 2, 5, 5, 0, 0, 0, 0, 1, 1, 1, 0, 0],
            [1, 1, 1, 0, 0, 0, 0, 2, 2, 5, 5, 0, 0, 0, 0, 1, 1, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 3, 3, 0, 0, 2, 2, 2, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 3, 3, 0, 0, 2, 2, 2, 0, 0],
            [0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 4, 4, 1, 3, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 4, 4, 1, 3, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0],
            [0, 0, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2],
            [0, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 2, 2, 0, 0, 0, 3, 0, 0, 2],
            [0, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0]
        ],
            # poziom 2
        [
            [2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1],
            [2, 2, 0, 5, 1, 0, 0, 0, 0, 1, 0, 0, 0, 3, 0, 1, 5, 0, 1, 1],
            [0, 0, 0, 5, 1, 0, 0, 0, 1, 9, 1, 0, 0, 3, 0, 1, 5, 0, 0, 0],
            [0, 0, 0, 0, 1, 0, 0, 2, 2, 2, 2, 2, 0, 0, 0, 1, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3],
            [3, 3, 3, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 3, 3, 3],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 1, 1, 1, 0, 0, 0, 0, 4, 4, 0, 0, 0, 0, 1, 1, 1, 0, 0],
            [0, 0, 1, 1, 1, 0, 0, 0, 0, 4, 4, 0, 0, 0, 0, 1, 1, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 2, 2, 2, 0, 0, 2, 2, 2, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        ],
        # poziom 3
            [
                [0, 0, 0, 0, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0], #linia wygenerowana przez AI
                [0, 2, 2, 0, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0], #linia wygenerowana przez AI
                [0, 2, 2, 0, 0, 0, 0, 4, 4, 4, 4, 4, 4, 0, 0, 0, 0, 3, 3, 3], #linia wygenerowana przez AI
                [0, 0, 0, 0, 0, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 0, 0, 3, 3, 3], #linia wygenerowana przez AI
                [0, 0, 0, 0, 4, 4, 4, 0, 0, 0, 0, 0, 0, 4, 4, 4, 0, 0, 0, 0], #linia wygenerowana przez AI
                [5, 5, 0, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 4, 0, 5, 5], #linia wygenerowana przez AI
                [5, 5, 0, 4, 4, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 4, 4, 0, 5, 5], #linia wygenerowana przez AI
                [3, 3, 0, 4, 4, 0, 0, 0, 0, 1, 9, 1, 0, 0, 0, 4, 4, 0, 3, 3], #linia wygenerowana przez AI
                [3, 3, 0, 4, 4, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 4, 4, 0, 3, 3], #linia wygenerowana przez AI
                [0, 0, 0, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 4, 0, 0, 0], #linia wygenerowana przez AI
                [0, 0, 0, 0, 4, 4, 4, 0, 0, 0, 0, 0, 0, 4, 4, 4, 0, 2, 2, 0], #linia wygenerowana przez AI
                [3, 3, 3, 0, 0, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 0, 0, 2, 2, 0], #linia wygenerowana przez AI
                [3, 3, 3, 0, 0, 0, 0, 4, 4, 4, 4, 4, 4, 0, 0, 0, 0, 0, 0, 0], #linia wygenerowana przez AI
                [0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 0, 0, 0, 0], #linia wygenerowana przez AI
                [0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 0, 0, 0, 0] #linia wygenerowana przez AI
            ]

    ]
        self.current_lvl = 0
        self.map_grid = self.poziomy_map[self.current_lvl]
        self.enemies_in_current_wave = list(self.poziomy_fal[self.current_wave])
        self.generate_map()
        pygame.font.init()
        self.hud_font = pygame.font.SysFont("Arial", 20)
        self.game_result_font = pygame.font.SysFont("Arial", 80)
        self.game_over = False
        self.win = False
        pygame.mixer.init()
        try:
            self.dzwiek_strzalu = pygame.mixer.Sound("shoot_sound.wav")
            self.dzwiek_strzalu.set_volume(0.5)
        except:
            print("Nie znaleziono pliku z dzwiekiem")
            self.dzwiek_strzalu = None
        self.dzwiek_przegranej_playing = False
        try:
            self.dzwiek_przegranej = pygame.mixer.Sound("game_over_sound.wav")
            self.dzwiek_przegranej.set_volume(0.99)
        except:
            print("Nie znaleziono pliku z dzwiekiem")
            self.dzwiek_przegranej = None
    def laduj_poziom(self, nr_poziomu):
        self.current_lvl = nr_poziomu
        self.current_wave = 0
        self.tiles = []
        self.enemies = []
        self.powerups = []
        self.player.bullets = []
        self.player.x = 120
        self.player.y = 120
        self.player.hitbox.x = 40
        self.player.hitbox.y = 40
        self.map_grid = self.poziomy_map[self.current_lvl]
        self.enemies_in_current_wave = list(self.poziomy_fal[self.current_wave])
        self.generate_map()
        self.spawn_timer = 0
        print(f"Zalodowano poziom {self.current_lvl + 1}")
    def generate_map(self):
        row_nr = 0
        for row in self.map_grid:
            col_nr = 0
            for col in row:
                x = col_nr * 40
                y = row_nr * 40
                if col == 1:
                    self.tiles.append(Tile(x, y, "BRICK"))
                elif col == 2:
                    self.tiles.append(Tile(x, y, "STEEL"))
                elif col == 3:
                    self.tiles.append(Tile(x, y, "WATER"))
                elif col == 4:
                    self.tiles.append(Tile(x, y, "ICE"))
                elif col == 5:
                    self.tiles.append(Tile(x, y, "BUSH"))
                elif col == 9:
                    self.tiles.append(Tile(x, y, "BASE"))
                    self.base_x = 40
                    self.base_y = 40
                col_nr += 1

            row_nr += 1
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.dzwiek_strzalu != None and not self.game_over and not self.win:
                        self.dzwiek_strzalu.play()
    def draw(self):
        self.display.fill((0, 0, 100))
        for t in self.tiles:
            if t.type != "BUSH":
                t.draw(self.display)
        for p in self.powerups:
            p.draw(self.display)
        self.player.draw(self.display)
        if self.czas_tarczy > 0:
            srodek_x = self.player.x +20
            srodek_y = self.player.y +20
            promien = 25
            pygame.draw.circle(self.display, (0, 191, 255), (srodek_x, srodek_y), promien, 3) #linia wygenerowana przez AI
        for e in self.enemies:
            e.draw(self.display)
            for b in e.bullets:
                b.draw(self.display)
        for i in self.player.bullets:
            i.draw(self.display)
        for t in self.tiles:
            if t.type == "BUSH":
                t.draw(self.display)
        hp_hud = self.hud_font .render(f"HP: {self.player.hp}", True, (255, 255, 255))
        wave_hud = self.hud_font.render(f"Fala nr: {self.current_wave + 1}", True, (255, 255, 255)) #+1 bo numeracja current_wave jest od 0
        lvl_hud = self.hud_font.render(f"Poziom nr: {self.current_lvl + 1}", True, (255, 255, 255))
        self.display.blit(hp_hud, (SCREEN_WIDTH - 100, 20))
        self.display.blit(lvl_hud, (SCREEN_WIDTH - 100, 40))
        self.display.blit(wave_hud, (SCREEN_WIDTH - 100, 60))
        if self.game_over:
            game_over_hud = self.game_result_font .render(f"Game Over!", True, (255, 0, 0))
            self.display.blit(game_over_hud, (SCREEN_WIDTH//2 - SCREEN_WIDTH * 0.2, SCREEN_HEIGHT//2 - SCREEN_HEIGHT * 0.1))
        if self.win:
            win_hud = self.game_result_font .render(f"You win!", True, (0, 0, 255))
            self.display.blit(win_hud, (SCREEN_WIDTH//2 - SCREEN_WIDTH * 0.2, SCREEN_HEIGHT//2 - SCREEN_HEIGHT * 0.1))
        pygame.display.flip()

    def stworz_wroga(self, player, other_enemies, tiles):
        znaleziono_miejsce = False
        while not znaleziono_miejsce:
            losowe_x = random.randint(0, SCREEN_WIDTH)
            losowe_y = random.randint(0, SCREEN_HEIGHT)

            testowy_spawn = pygame.Rect(losowe_x, losowe_y, 40, 40)
            kolizja_gracz = testowy_spawn.colliderect(player.hitbox)
            kolizja_wrogowie = False
            for i in other_enemies:
                if testowy_spawn.colliderect(i.hitbox):
                    kolizja_wrogowie = True
                    break
            kolizja_sciany = False
            for i in tiles:
                if testowy_spawn.colliderect(i.hitbox):
                    kolizja_sciany = True
                    break

            if not kolizja_gracz and not kolizja_wrogowie and not kolizja_sciany:
                znaleziono_miejsce = True
        return losowe_x, losowe_y
    def update(self):
        if self.game_over:
            return
        if self.win:
            return
        self.powerup_timer += 1
        if self.powerup_timer == self.powerup_spawn_delay:
            self.powerup_timer = 0
            p_x, p_y = self.stworz_wroga(self.player, self.enemies, self.tiles)
            typ_powerup = random.choice(["HEAL", "BOMB", "SPEED", "R_FIRE", "SHIELD"])
            self.powerups.append(PowerUp(p_x, p_y, typ_powerup))
            print(f"pojawil sie powerup typu: {typ_powerup} na pozycji {p_x}, {p_y}")
        pozostale_powerupy = []
        for p in self.powerups:
            if self.player.hitbox.colliderect(p.hitbox):
                if p.type == "HEAL":
                    self.player.hp += 1
                    print("Zebrano heal boost")
                elif p.type == "SPEED":
                    self.czas_speed_boost = 600
                    print("Zebrano speed boost")
                elif p.type == "SHIELD":
                    self.czas_tarczy = 600
                    print("Zebrano shield boost")
                elif p.type == "R_FIRE":
                    self.czas_rapid_fire = 600
                    print("Zebrano rapid fire boost")
                elif p.type == "BOMB":
                    self.enemies = []
                    print("Zebrano bombe, wrogowie zniszczeni")
            else:
                pozostale_powerupy.append(p)
        self.powerups = pozostale_powerupy
        self.spawn_timer += 1
        if self.spawn_timer >= self.spawn:
            self.spawn_timer = 0
            if len(self.enemies_in_current_wave) > 0:
                new_enemy_x, new_enemy_y = self.stworz_wroga(self.player, self.enemies, self.tiles)
                # typ_wroga = random.choice(["normal", "armored", "fast", "shooter"])
                typ_wroga = self.enemies_in_current_wave.pop(0)
                if typ_wroga == "normal":
                    self.enemies.append(EnemyTank(new_enemy_x, new_enemy_y))
                    print("pojawil sie normalny czolg")
                elif typ_wroga == "armored":
                    self.enemies.append(ArmoredTank(new_enemy_x, new_enemy_y))
                    print("pojawil sie opancerzony czolg")
                elif typ_wroga == "fast":
                    self.enemies.append(FastTank(new_enemy_x, new_enemy_y))
                    print("pojawil sie szybki czolg")
                elif typ_wroga == "shooter":
                    self.enemies.append(ShooterTank(new_enemy_x, new_enemy_y))
                    print("pojawil sie czolg shooter")

                print(f"laczna liczba wrogow {len(self.enemies)}")

        self.player.update(self.tiles, self.enemies)
        if self.czas_rapid_fire > 0 and self.player.cooldown > 10:
            self.player.cooldown = 10
        if self.czas_speed_boost > 0:
            self.player.speed = 7
        else:
            self.player.speed = 4
        for t in self.tiles:
            if t.type == "BASE":
                base_x = t.x
                base_y = t.y
                break
        for e in self.enemies:
            bariery_dla_bota = []
            for t in self.tiles:
                if t.type != "BUSH" and t.type != "ICE":
                    bariery_dla_bota.append(t)
            e.update(self.player.x, self.player.y, self.player, self.enemies, bariery_dla_bota, base_x, base_y)
            for b in self.player.bullets:
                if b.hitbox.colliderect(e.hitbox) and b.active:
                    e.hp -= 1
                    b.active = False
                    print(f"przeciwnik trafiony! pozostale zycia przeciwnika: {e.hp}")
            for i in e.bullets:
                if i.hitbox.colliderect(self.player.hitbox) and i.active:
                    i.active = False
                    if self.czas_tarczy > 0:
                        print("tarcza zatrzymala pocisk")
                    else:
                        self.player.hp -= 1
                        print(f"Zostales trafiony! zostalo ci {self.player.hp} zyc")
                        if self.player.hp == 0:
                            self.game_over = True
                            if self.dzwiek_przegranej != None and not self.dzwiek_przegranej_playing:
                                self.dzwiek_przegranej.play()
                                self.dzwiek_przegranej_playing = True


        pozostali_wrogowie = []
        for i in self.enemies:
            if i.hp > 0:
                pozostali_wrogowie.append(i)
            else:
                print("przeciwnik wyeliminowany")
        self.enemies = pozostali_wrogowie
        if len(self.enemies) == 0 and len(self.enemies_in_current_wave) == 0:
            if self.current_wave < len(self.poziomy_fal) - 1:
                self.current_wave += 1
                self.enemies_in_current_wave = list(self.poziomy_fal[self.current_wave])
                self.spawn_timer = 0
                print(f"Rozpoczela sie fala nr {self.current_wave + 1}")
            elif self.current_lvl < len(self.poziomy_map) - 1:
                print(f"Ukonczyles poziom {self.current_lvl+1}, ladowanie kolejnego")
                self.laduj_poziom(self.current_lvl + 1)
            else:
                print("Przeszedles wszystkie poziomy, wygrales!")
                self.win = True
        for b in self.player.bullets:
            if not b.active:
                continue
            pozostale_kafelki = []
            hit = False
            for t in self.tiles:
                if b.hitbox.colliderect(t.hitbox) and (t.type == "WATER" or t.type == "BUSH" or t.type == "ICE"):
                    pozostale_kafelki.append(t)
                    continue
                if b.hitbox.colliderect(t.hitbox) and not hit:
                    b.active = False
                    hit = True
                    if t.type == "BRICK":
                        print("Cegla zniszczona")
                        continue #cegla nie zostaje dodana do pozostale kafelki
                    if t.type == "BASE":
                        print("Zniszczyles wlasna baze! Koniec gry")
                        self.game_over = True
                        if self.dzwiek_przegranej != None and not self.dzwiek_przegranej_playing:
                            self.dzwiek_przegranej.play()
                            self.dzwiek_przegranej_playing = True
                pozostale_kafelki.append(t)
            self.tiles = pozostale_kafelki
        for e in self.enemies:
            for b in e.bullets:
                if not b.active:
                    continue
                pozostale_kafelki = []
                hit = False
                for t in self.tiles:
                    if b.hitbox.colliderect(t.hitbox) and (t.type == "WATER" or t.type == "BUSH" or t.type == "ICE") :
                        pozostale_kafelki.append(t)
                        continue
                    if b.hitbox.colliderect(t.hitbox) and not hit:
                        b.active = False
                        hit = True
                        if t.type == "BRICK":
                            print("Cegla zniszcxona")
                            continue
                        if t.type == "BASE":
                            print("Baza zostala zniszczona! Koniec gry")
                            self.game_over = True
                            if self.dzwiek_przegranej != None and not self.dzwiek_przegranej_playing:
                                self.dzwiek_przegranej.play()
                                self.dzwiek_przegranej_playing = True
                    pozostale_kafelki.append(t)
                self.tiles = pozostale_kafelki
        if self.czas_tarczy > 0:
            self.czas_tarczy -= 1
        if self.czas_rapid_fire > 0:
            self.czas_rapid_fire -= 1
        if self.czas_speed_boost > 0:
            self.czas_speed_boost -= 1
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        pygame.quit()
        sys.exit()
