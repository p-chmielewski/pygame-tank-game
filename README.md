# Gra w czołgi (Python + pygame)

Gra 2D napisana w Pythonie z użyciem biblioteki pygame, inspirowana grą Battle City. Sterujesz czołgiem i bronisz bazy przed falami wrogich czołgów. 


## Zasady gry

- Zaczynasz z **5 punktami zdrowia**. Każde trafienie przez wrogi pocisk odbiera jeden.
- Wrogowie pojawiają się **falami**. Po pokonaniu wszystkich fal poziomu przechodzisz do następnego. Są **3 poziomy**, każdy z inną mapą.
- Wygrywasz po przejściu wszystkich poziomów. Przegrywasz, gdy stracisz całe zdrowie albo **zostanie zniszczona baza** (także Twoim własnym pociskiem).
- Wrogowie atakują albo gracza, albo bazę, w zależności od tego, co jest bliżej.

## Sterowanie

| Klawisz | Akcja |
|---------|-------|
| Strzałki lub W, A, S, D | ruch |
| Spacja | strzał |

## Wrogowie

| Typ | Prędkość | Zdrowie | Uwagi |
|-----|----------|---------|-------|
| Zwykły | średnia | 3 | strzela co 4 s |
| Szybki | duża | 2 | trudny do trafienia |
| Opancerzony | mała | 5 | wytrzymały |
| Strzelec | mała | 3 | strzela co 2 s, szybsze pociski |

## Elementy mapy

| Element | Czołg przejedzie | Pocisk przeleci | Można zniszczyć |
|---------|:---:|:---:|:---:|
| Cegła | nie | nie | tak |
| Stal | nie | nie | nie |
| Woda | nie | tak | nie |
| Krzaki | tak | tak | nie |
| Lód | tak (ślizga się) | tak | nie |

Na lodzie czołg nie zatrzymuje się od razu, tylko ślizga się dalej w obranym kierunku.

## Ulepszenia

Co kilka sekund w losowym miejscu pojawia się jedno z ulepszeń:

- **Tarcza**: chroni przed pociskami przez 10 s
- **Super prędkość**: szybszy ruch przez 10 s
- **Rapid fire**: szybsze strzelanie przez 10 s
- **Uleczenie**: +1 punkt zdrowia
- **Bomba**: niszczy wszystkich wrogów obecnych na mapie

## Wymagania

- Python 3.10 lub nowszy
- pygame



## Uruchomienie

Uruchom z głównego folderu projektu (grafiki są ładowane względem tego folderu):

```bash
python main.py
```

## Struktura projektu

```
├── main.py             punkt wejścia
├── engine.py           pętla gry, mapy, fale, kolizje, ulepszenia
├── constants.py        rozmiar okna i FPS
├── entities/
│   ├── game_object.py  klasa bazowa
│   ├── tank.py         klasa bazowa czołgu
│   ├── player_tank.py  czołg gracza
│   ├── enemy_tank.py   wrogowie (zwykły, opancerzony, szybki, strzelec)
│   ├── bullet.py       pociski
│   └── powerup.py      ulepszenia
├── map/
│   └── tile.py         kafelki mapy
└── *.png               grafiki
```

## Zasoby

**Grafiki:** wszystkie wykonane przeze mnie.

**Dźwięki** (z [Freesound](https://freesound.org)):

- „laser one-shot #1.wav" autorstwa **djfroyd**, https://freesound.org/s/348164/, licencja [Creative Commons Attribution 3.0](https://creativecommons.org/licenses/by/3.0/). Użyty jako dźwięk strzału.
- „Game Over 01 Remastered.wav" autorstwa **LilMati**, https://freesound.org/s/434110/, licencja [Creative Commons 0](https://creativecommons.org/publicdomain/zero/1.0/). Użyty jako dźwięk przegranej.

Pliki dźwiękowe to `shoot_sound.wav` i `game_over_sound.wav`. Jeśli ich brakuje, gra uruchomi się bez dźwięku.

## Screenshot gameplay'u
![Rozgrywka](gameplay_screenshot.png)
