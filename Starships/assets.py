import pygame
import random


# Sötét lopakodó (RAM) színpaletta és utánégető színek
STEALTH_DARK = (52, 56, 62)
STEALTH_MID = (68, 73, 81)
STEALTH_LIGHT = (88, 94, 104)
CANOPY_GOLD_TINT = (36, 48, 62)
NOZZLE_OUTER = (42, 45, 50)
NOZZLE_INNER = (110, 75, 35)
AFTERBURNER_ORANGE = (255, 145, 30)
AFTERBURNER_CORE = (255, 240, 170)
OUTLINE = (22, 24, 28)


def draw_aircraft(surface, x, y,):
    def pt(dx, dy):
        return (round(x + dx*0.5 ), round(y + dy * 0.5))

    # 1. Utánégető lángcsóva (lefelé, +y irányba)
    flame_outer = [
        pt(-14, 84),
        pt(-18, 112),
        pt(0, 132),
        pt(18, 112),
        pt(14, 84),
    ]
    pygame.draw.polygon(surface, AFTERBURNER_ORANGE, flame_outer)

    flame_core = [
        pt(-8, 84),
        pt(-9, 102),
        pt(0, 116),
        pt(9, 102),
        pt(8, 84),
    ]
    pygame.draw.polygon(surface, AFTERBURNER_CORE, flame_core)

    # 2. Főszárnyak
    left_wing = [
        pt(-18, -35),
        pt(-118, 32),
        pt(-116, 48),
        pt(-38, 54),
        pt(-20, 28),
    ]
    pygame.draw.polygon(surface, STEALTH_MID, left_wing)
    pygame.draw.polygon(surface, OUTLINE, left_wing, 2)

    right_wing = [
        pt(18, -35),
        pt(118, 32),
        pt(116, 48),
        pt(38, 54),
        pt(20, 28),
    ]
    pygame.draw.polygon(surface, STEALTH_MID, right_wing)
    pygame.draw.polygon(surface, OUTLINE, right_wing, 2)

    # Szárnyak belső panelei
    left_wing_panel = [
        pt(-24, -22),
        pt(-96, 31),
        pt(-42, 44),
        pt(-22, 18),
    ]
    pygame.draw.polygon(surface, STEALTH_LIGHT, left_wing_panel)
    pygame.draw.polygon(surface, OUTLINE, left_wing_panel, 1)

    right_wing_panel = [
        pt(24, -22),
        pt(96, 31),
        pt(42, 44),
        pt(22, 18),
    ]
    pygame.draw.polygon(surface, STEALTH_LIGHT, right_wing_panel)
    pygame.draw.polygon(surface, OUTLINE, right_wing_panel, 1)

    # 3. Vízszintes vezérsíkok
    left_tailplane = [
        pt(-20, 42),
        pt(-68, 76),
        pt(-66, 88),
        pt(-20, 86),
    ]
    pygame.draw.polygon(surface, STEALTH_DARK, left_tailplane)
    pygame.draw.polygon(surface, OUTLINE, left_tailplane, 2)

    right_tailplane = [
        pt(20, 42),
        pt(68, 76),
        pt(66, 88),
        pt(20, 86),
    ]
    pygame.draw.polygon(surface, STEALTH_DARK, right_tailplane)
    pygame.draw.polygon(surface, OUTLINE, right_tailplane, 2)

    # 4. Központi törzs
    fuselage = [
        pt(0, -118),       # Orrcsúcs (felfelé)
        pt(-14, -78),
        pt(-24, -42),
        pt(-24, 58),
        pt(-18, 84),
        pt(18, 84),
        pt(24, 58),
        pt(24, -42),
        pt(14, -78),
    ]
    pygame.draw.polygon(surface, STEALTH_MID, fuselage)
    pygame.draw.polygon(surface, OUTLINE, fuselage, 2)

    # Gerinc- és légbeömlő-élek
    spine_ridge = [
        pt(0, -60),
        pt(-9, -48),
        pt(-9, 52),
        pt(9, 52),
        pt(9, -48),
    ]
    pygame.draw.polygon(surface, STEALTH_LIGHT, spine_ridge)
    pygame.draw.polygon(surface, OUTLINE, spine_ridge, 1)

    # 5. Függőleges vezérsíkok
    left_vertical_fin = [
        pt(-12, 28),
        pt(-36, 74),
        pt(-28, 82),
        pt(-10, 64),
    ]
    pygame.draw.polygon(surface, STEALTH_LIGHT, left_vertical_fin)
    pygame.draw.polygon(surface, OUTLINE, left_vertical_fin, 2)

    right_vertical_fin = [
        pt(12, 28),
        pt(36, 74),
        pt(28, 82),
        pt(10, 64),
    ]
    pygame.draw.polygon(surface, STEALTH_LIGHT, right_vertical_fin)
    pygame.draw.polygon(surface, OUTLINE, right_vertical_fin, 2)

    # 6. Hajtómű fúvóka
    nozzle_ring = [
        pt(-16, 72),
        pt(-13, 88),
        pt(13, 88),
        pt(16, 72),
    ]
    pygame.draw.polygon(surface, NOZZLE_OUTER, nozzle_ring)
    pygame.draw.polygon(surface, OUTLINE, nozzle_ring, 2)

    nozzle_interior = [
        pt(-10, 75),
        pt(-8, 85),
        pt(8, 85),
        pt(10, 75),
    ]
    pygame.draw.polygon(surface, NOZZLE_INNER, nozzle_interior)

    # 7. Pilótafülke
    canopy = [
        pt(0, -78),
        pt(-7, -56),
        pt(-6, -34),
        pt(0, -28),
        pt(6, -34),
        pt(7, -56),
    ]
    pygame.draw.polygon(surface, CANOPY_GOLD_TINT, canopy)
    pygame.draw.polygon(surface, OUTLINE, canopy, 2)

SHOOTS=[]
def add_shoot(x, y):
    w, h = 10, 20
    SHOOTS.append((x - w // 2, y - 125, w, h))


def draw_shoots(surface, speed=3):
    updated = []
    for sh_x, sh_y, sh_w, sh_h in SHOOTS:
        new_y = sh_y - speed
        if new_y + sh_h > 0:
            pygame.draw.ellipse(surface, "blue", (sh_x, new_y, sh_w, sh_h))
            updated.append((sh_x, new_y, sh_w, sh_h))
    SHOOTS[:] = updated

UFO_OUTLINE = (24, 20, 32)
UFO_HULL = (115, 55, 185)     # pop-lila külső perem
UFO_TRIM = (165, 105, 235)    # világosabb belső perem
UFO_DOME = (70, 210, 210)     # türkiz/üveghatású kupola
UFO_LIGHT_A = (255, 245, 150)
UFO_LIGHT_B = (255, 90, 175)


UFO_OUTLINE = (22, 16, 30)
UFO_UNDERBELLY = (75, 32, 130)   # alsó "has" -> 2.5D vastagság
UFO_RIM_DARK = (125, 55, 195)    # fő csészealjtest
UFO_RIM_LIGHT = (185, 120, 245)  # felső perem
UFO_DOME = (95, 225, 225)        # türkiz kupola
UFO_LIGHT_A = (255, 245, 150)
UFO_LIGHT_B = (255, 95, 175)


def ufo(surface, x, y):
    # 1. Alsó test / has (lejjebb tolva a 2.5D térhatásért)
    underbelly = pygame.Rect(x - 22, y - 2, 44, 14)
    pygame.draw.ellipse(surface, UFO_UNDERBELLY, underbelly)
    pygame.draw.ellipse(surface, UFO_OUTLINE, underbelly, 2)

    # 2. Fő csészealj-perem (szögletesebb poligon + íves élek)
    hull = [
        (x - 30, y - 4),
        (x - 20, y - 13),
        (x + 20, y - 13),
        (x + 30, y - 4),
        (x + 20, y + 5),
        (x - 20, y + 5),
    ]
    pygame.draw.polygon(surface, UFO_RIM_DARK, hull)
    pygame.draw.polygon(surface, UFO_OUTLINE, hull, 2)

    # 3. Felső kiemelt perem
    upper_rim = pygame.Rect(x - 21, y - 10, 42, 10)
    pygame.draw.ellipse(surface, UFO_RIM_LIGHT, upper_rim)
    pygame.draw.ellipse(surface, UFO_OUTLINE, upper_rim, 1)

    # 4. Kupola a tetején (kicsit hátrébb/feljebb)
    dome = pygame.Rect(x - 10, y - 18, 20, 13)
    pygame.draw.ellipse(surface, UFO_DOME, dome)
    pygame.draw.ellipse(surface, UFO_OUTLINE, dome, 2)

    # Csillogás a kupolán
    pygame.draw.arc(surface, (235, 255, 255), (x - 8, y - 16, 16, 9), 0.3, 2.5, 2)

    # 5. Körbefutó fények a csészealj peremén
    lights = [
        ((x - 24, y - 4), UFO_LIGHT_A),
        ((x - 12, y + 1), UFO_LIGHT_B),
        ((x, y + 3), UFO_LIGHT_A),
        ((x + 12, y + 1), UFO_LIGHT_B),
        ((x + 24, y - 4), UFO_LIGHT_A),
    ]
    for (lx, ly), color in lights:
        pygame.draw.circle(surface, color, (lx, ly), 2.5)
        pygame.draw.circle(surface, UFO_OUTLINE, (lx, ly), 2.5, 1)

enemies=[]

import random

enemies = []

def generate_enemiess(num, width, height):
    for _ in range(num):
        x = random.randint(0, width - 60)
        y = random.randint(0, height // 4 + 28)

        if len(enemies) == 0:
            enemies.append((x, y))
        else:
            good = False
            while not good:
                good = True
                for ex, ey in enemies:
                    if abs(x - ex) < 60 and abs(y - ey) < 28:
                        good = False
                        break
                if not good:
                    x = random.randint(0, width - 60)
                    y = random.randint(0, height // 4 + 28)
            enemies.append((x, y))

def draw_ufo(surface):
    for x,y in enemies:
        ufo(surface,x,y)

