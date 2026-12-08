import pygame
import sys

WHITE = (255, 255, 255)
SILVER = (210, 215, 220)
DARK_GRAY = (80, 90, 100)
RED_ACCENT = (220, 50, 50)
COCKPIT_BLUE = (40, 120, 180)
OUTLINE = (30, 30, 30)


def draw_aircraft(screen, x, y):

    left_tailplane = [
        (x - 85, y - 6),
        (x - 115, y - 38),
        (x - 130, y - 38),
        (x - 105, y - 6),
    ]
    pygame.draw.polygon(screen, WHITE, left_tailplane)
    pygame.draw.polygon(screen, OUTLINE, left_tailplane, 2)

    right_tailplane = [
        (x - 85, y + 6),
        (x - 115, y + 38),
        (x - 130, y + 38),
        (x - 105, y + 6),
    ]
    pygame.draw.polygon(screen, WHITE, right_tailplane)
    pygame.draw.polygon(screen, OUTLINE, right_tailplane, 2)

    left_wing = [
        (x + 25, y - 12),
        (x - 35, y - 115),
        (x - 65, y - 115),
        (x - 20, y - 12),
    ]
    pygame.draw.polygon(screen, WHITE, left_wing)
    pygame.draw.polygon(screen, OUTLINE, left_wing, 2)

    right_wing = [
        (x + 25, y + 12),
        (x - 35, y + 115),
        (x - 65, y + 115),
        (x - 20, y + 12),
    ]
    pygame.draw.polygon(screen, WHITE, right_wing)
    pygame.draw.polygon(screen, OUTLINE, right_wing, 2)


    left_wingtip = [
        (x - 35, y - 115),
        (x - 45, y - 115),
        (x - 41, y - 98),
        (x - 32, y - 98),
    ]
    pygame.draw.polygon(screen, RED_ACCENT, left_wingtip)
    pygame.draw.polygon(screen, OUTLINE, left_wingtip, 2)

    right_wingtip = [
        (x - 35, y + 115),
        (x - 45, y + 115),
        (x - 41, y + 98),
        (x - 32, y + 98),
    ]
    pygame.draw.polygon(screen, RED_ACCENT, right_wingtip)
    pygame.draw.polygon(screen, OUTLINE, right_wingtip, 2)

    # 3. Törzs (orr jobbra, farok balra)
    fuselage = [
        (x - 122, y - 6),
        (x - 75, y - 13),
        (x + 65, y - 14),
        (x + 118, y),
        (x + 65, y + 14),
        (x - 75, y + 13),
        (x - 122, y + 6),
    ]
    pygame.draw.polygon(screen, SILVER, fuselage)
    pygame.draw.polygon(screen, OUTLINE, fuselage, 2)


    vertical_fin = [
        (x - 82, y - 4),
        (x - 118, y - 3),
        (x - 118, y + 3),
        (x - 82, y + 4),
    ]
    pygame.draw.polygon(screen, RED_ACCENT, vertical_fin)
    pygame.draw.polygon(screen, OUTLINE, vertical_fin, 2)


    cockpit = [
        (x + 25, y - 8),
        (x + 52, y - 6),
        (x + 68, y),
        (x + 52, y + 6),
        (x + 25, y + 8),
    ]
    pygame.draw.polygon(screen, COCKPIT_BLUE, cockpit)
    pygame.draw.polygon(screen, OUTLINE, cockpit, 2)


    nose_cone = [
        (x + 95, y - 7),
        (x + 118, y),
        (x + 95, y + 7),
    ]
    pygame.draw.polygon(screen, DARK_GRAY, nose_cone)
    pygame.draw.polygon(screen, OUTLINE, nose_cone, 2)


  