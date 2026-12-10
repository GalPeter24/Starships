import pygame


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


def draw_aircraft(surface, x, y):
    """
    Felülnézetes F-35 jellegű vadászgépet rajzol poligonokból az (x, y) pont köré.
    - Orr: felfelé (-y)
    - Hajtómű: lefelé (+y)
    """

    # 1. Utánégető lángcsóva (lefelé, +y irányba)
    flame_outer = [
        (x - 14, y + 84),
        (x - 18, y + 112),
        (x, y + 132),
        (x + 18, y + 112),
        (x + 14, y + 84),
    ]
    pygame.draw.polygon(surface, AFTERBURNER_ORANGE, flame_outer)

    flame_core = [
        (x - 8, y + 84),
        (x - 9, y + 102),
        (x, y + 116),
        (x + 9, y + 102),
        (x + 8, y + 84),
    ]
    pygame.draw.polygon(surface, AFTERBURNER_CORE, flame_core)

    # 2. Főszárnyak (trapéz/delta jellegű lopakodó szárnyak, balra és jobbra)
    left_wing = [
        (x - 18, y - 35),
        (x - 118, y + 32),
        (x - 116, y + 48),
        (x - 38, y + 54),
        (x - 20, y + 28),
    ]
    pygame.draw.polygon(surface, STEALTH_MID, left_wing)
    pygame.draw.polygon(surface, OUTLINE, left_wing, 2)

    right_wing = [
        (x + 18, y - 35),
        (x + 118, y + 32),
        (x + 116, y + 48),
        (x + 38, y + 54),
        (x + 20, y + 28),
    ]
    pygame.draw.polygon(surface, STEALTH_MID, right_wing)
    pygame.draw.polygon(surface, OUTLINE, right_wing, 2)

    # Szárnyak belső panelei (finom kontraszt a lopakodó borításhoz)
    left_wing_panel = [
        (x - 24, y - 22),
        (x - 96, y + 31),
        (x - 42, y + 44),
        (x - 22, y + 18),
    ]
    pygame.draw.polygon(surface, STEALTH_LIGHT, left_wing_panel)
    pygame.draw.polygon(surface, OUTLINE, left_wing_panel, 1)

    right_wing_panel = [
        (x + 24, y - 22),
        (x + 96, y + 31),
        (x + 42, y + 44),
        (x + 22, y + 18),
    ]
    pygame.draw.polygon(surface, STEALTH_LIGHT, right_wing_panel)
    pygame.draw.polygon(surface, OUTLINE, right_wing_panel, 1)

    # 3. Vízszintes vezérsíkok (stabilizátorok a farokrésznél, lejjebb)
    left_tailplane = [
        (x - 20, y + 42),
        (x - 68, y + 76),
        (x - 66, y + 88),
        (x - 20, y + 86),
    ]
    pygame.draw.polygon(surface, STEALTH_DARK, left_tailplane)
    pygame.draw.polygon(surface, OUTLINE, left_tailplane, 2)

    right_tailplane = [
        (x + 20, y + 42),
        (x + 68, y + 76),
        (x + 66, y + 88),
        (x + 20, y + 86),
    ]
    pygame.draw.polygon(surface, STEALTH_DARK, right_tailplane)
    pygame.draw.polygon(surface, OUTLINE, right_tailplane, 2)

    # 4. Központi törzs (orrtól felfelé a hajtóműig lefelé)
    fuselage = [
        (x, y - 118),        # Orrcsúcs (felfelé)
        (x - 14, y - 78),
        (x - 24, y - 42),
        (x - 24, y + 58),
        (x - 18, y + 84),
        (x + 18, y + 84),
        (x + 24, y + 58),
        (x + 24, y - 42),
        (x + 14, y - 78),
    ]
    pygame.draw.polygon(surface, STEALTH_MID, fuselage)
    pygame.draw.polygon(surface, OUTLINE, fuselage, 2)

    # Gerinc- és légbeömlő-élek (a törzs felső/középső részén)
    spine_ridge = [
        (x, y - 92),
        (x - 9, y - 48),
        (x - 9, y + 52),
        (x + 9, y + 52),
        (x + 9, y - 48),
    ]
    pygame.draw.polygon(surface, STEALTH_LIGHT, spine_ridge)
    pygame.draw.polygon(surface, OUTLINE, spine_ridge, 1)

    # 5. Függőleges vezérsíkok (szétálló iker-vezérsíkok felülnézetből)
    left_vertical_fin = [
        (x - 12, y + 46),
        (x - 36, y + 74),
        (x - 28, y + 82),
        (x - 10, y + 64),
    ]
    pygame.draw.polygon(surface, STEALTH_LIGHT, left_vertical_fin)
    pygame.draw.polygon(surface, OUTLINE, left_vertical_fin, 2)

    right_vertical_fin = [
        (x + 12, y + 46),
        (x + 36, y + 74),
        (x + 28, y + 82),
        (x + 10, y + 64),
    ]
    pygame.draw.polygon(surface, STEALTH_LIGHT, right_vertical_fin)
    pygame.draw.polygon(surface, OUTLINE, right_vertical_fin, 2)

    # 6. Hajtómű fúvóka (alul, +y irányban)
    nozzle_ring = [
        (x - 16, y + 72),
        (x - 13, y + 88),
        (x + 13, y + 88),
        (x + 16, y + 72),
    ]
    pygame.draw.polygon(surface, NOZZLE_OUTER, nozzle_ring)
    pygame.draw.polygon(surface, OUTLINE, nozzle_ring, 2)

    nozzle_interior = [
        (x - 10, y + 75),
        (x - 8, y + 85),
        (x + 8, y + 85),
        (x + 10, y + 75),
    ]
    pygame.draw.polygon(surface, NOZZLE_INNER, nozzle_interior)

    # 7. Pilótafülke (kabintető az orr mögött)
    canopy = [
        (x, y - 78),
        (x - 7, y - 56),
        (x - 6, y - 34),
        (x, y - 28),
        (x + 6, y - 34),
        (x + 7, y - 56),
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
