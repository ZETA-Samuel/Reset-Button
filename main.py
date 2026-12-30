import pygame
import sys

pygame.init()

width,height = 800, 600

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Reset Button')
pygame.mouse.set_visible(False)

# player
player_width,player_height = 50,50
player = pygame.Rect(400,300,player_width,player_height)
speed = 200

# ghost
ghosts, recording, drawing = [],[],[]

# fixed fps
clock = pygame.time.Clock()
frame = 0


running = True

while running:
    dt = clock.tick(60)/1000
    dt = min(dt,0.5)

    mouse_pos = pygame.mouse.get_pos()

    screen.fill('pink')
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        

        # doesn't work that great
        # if event.type == pygame.KEYDOWN:
        #     if event.key == pygame.K_w:
        #         player.y -= 4


        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            print('Reset button pressed!!!')
            ghosts.append(recording)
            recording = []
            player.center = (width/2,height/2)

        if event.type == pygame.MOUSEBUTTONDOWN:
            drawing.append(mouse_pos)



    # print(mouse_pos)


    key = pygame.key.get_pressed()
    if key[pygame.K_a] or key[pygame.K_LEFT]:
        player.x -= speed * dt

    if key[pygame.K_d] or key[pygame.K_RIGHT]:
        player.x += speed * dt

    if key[pygame.K_w] or key[pygame.K_UP]:
        player.y -= speed * dt

    if key[pygame.K_s] or key[pygame.K_DOWN]:
        player.y += speed * dt

    if player.left <= 0:
        player.left = 0

    if player.right >= width:
        player.right = width

    if player.top <= 0:
        player.top = 0

    if player.bottom >= height:
        player.bottom = height

    # recording
    recording.append(player.topleft)

    for ghost in ghosts:
        pos = ghost[min(frame,len(ghost)-1)]
        pygame.draw.rect(screen,('red'),(*pos,player_width,player_height))

    for draw in drawing:
        pygame.draw.rect(screen,('black'),(*draw,10,10))


        # test
        # if key[pygame.K_1]:
        #     print('Sargam pressed 1')

    frame += 1

    pygame.draw.rect(screen,('blue'),player)
    pygame.draw.rect(screen,('black'),(*mouse_pos,10,10))


    pygame.display.update()

pygame.quit()
sys.exit()