import sys
import pygame
import assets
import menu

pygame.init()

WIDTH = 1440
HEIGHT = 1000



screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("STARSHIPS")
clock = pygame.time.Clock()

running = True
game_state = True  
generate_enemies=True

aircraft_x = WIDTH // 2
aircraft_y = HEIGHT // 2

shoot_cooldown=15

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_t:
                game_state = "menu"
            elif event.key in (pygame.K_ESCAPE, pygame.K_RETURN):
                game_state = True
          
    keys = pygame.key.get_pressed()

    if game_state:
        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and aircraft_x < WIDTH - 120:
            aircraft_x += 5
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and aircraft_x > 120:
            aircraft_x -= 5
        if (keys[pygame.K_UP] or keys[pygame.K_w]) and aircraft_y > 130:
            aircraft_y -= 5
        if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and aircraft_y < HEIGHT - 140:
            aircraft_y += 5
        if keys[pygame.K_SPACE] and shoot_cooldown == 0:
            assets.add_shoot(aircraft_x, aircraft_y)
            shoot_cooldown = 15

        if shoot_cooldown > 0:
            shoot_cooldown -= 1

        screen.fill("pink")
        assets.draw_aircraft(screen, aircraft_x, aircraft_y)

        if generate_enemies:
            assets.generate_enemiess(10,WIDTH,HEIGHT)
            generate_enemies=False

        assets.draw_ufo(screen)

        assets.draw_shoots(screen)
    elif game_state == "menu":
        screen.fill("pink")
        menu.draw_menu(screen, WIDTH, HEIGHT)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()