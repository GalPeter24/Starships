
import pygame
import aircraft

pygame.init()
WIDTH=1280
HEIGHT=720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Starships")
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    
    screen.fill("black")
    aircraft.draw_aircraft(screen, WIDTH // 2, HEIGHT // 2)

    pygame.display.flip()

    clock.tick(60)  


pygame.quit()