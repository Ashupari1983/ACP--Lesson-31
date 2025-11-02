import pygame

pygame.init()

screen_width, screen_height = 500, 500
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Pygame Window')

x, y = 250, 250
width, height = 100, 100
color = pygame.Color('blue')

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, color, (x, y, width, height))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
