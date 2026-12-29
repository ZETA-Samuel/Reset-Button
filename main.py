import pygame

pygame.init()

width,height = 800, 600

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Reset Button')

running = True

while running:
    screen.fill('pink')
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.update()