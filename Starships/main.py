import sys
import pygame 
import aircraft

pygame.init()

WIDTH=1440
HEIGHT=810

screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("    STARSHIPS   ")
clock= pygame.time.Clock()
running =True

aircraft_x=WIDTH//2
aircraft_y=HEIGHT//2

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    keys= pygame.key.get_pressed()
    if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and aircraft_x<1320:
        aircraft_x+=5 
        
    if (keys[pygame.K_LEFT] or keys[pygame.K_a])and aircraft_x>120:
        aircraft_x-=5 
    if (keys[pygame.K_UP] or keys[pygame.K_w]) and aircraft_y>130:
       aircraft_y-=5
    if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and aircraft_y<670:
        aircraft_y+=5

    screen.fill("pink")
    aircraft.draw_aircraft(screen,aircraft_x,aircraft_y)
    pygame.display.flip()

    clock.tick(60)
pygame.quit()