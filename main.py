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

# world settings
player_vel = 100 #(m/s)
gravity = 720     
max_fall = 900
pos = pygame.Vector2(player.topleft)

ground_rect = pygame.Rect(0,3*height/4,width,20)
solids = [ground_rect]


running = True

while running:
    dt = clock.tick(60)/1000
    dt = min(dt,0.05)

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
            pos.update(player.topleft)
            player_vel = 0
            frame = 0   # ghosts replay from the start


        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if any(player.move(0,1).colliderect(s) for s in solids):
                player_vel = -450

        if event.type == pygame.MOUSEBUTTONDOWN:
            drawing.append(mouse_pos)



    # print(mouse_pos)


    key = pygame.key.get_pressed()
    move = pygame.Vector2(0,0)

    if key[pygame.K_a] or key[pygame.K_LEFT]:
        move.x -= speed * dt

    if key[pygame.K_d] or key[pygame.K_RIGHT]:
        move.x += speed * dt

    if key[pygame.K_w] or key[pygame.K_UP]:
        move.y -= speed * dt

    if key[pygame.K_s] or key[pygame.K_DOWN]:
        move.y += speed * dt

    player_vel = min(player_vel + gravity * dt, max_fall)
    move.y += player_vel * dt

    # x-axis
    pos.x += move.x
    player.x = round(pos.x)
    for solid in solids:
        if player.colliderect(solid):
            if move.x > 0:
                player.right = solid.left
            elif move.x < 0:
                player.left = solid.right
            pos.x = player.x

    # y-axis
    pos.y += move.y
    player.y = round(pos.y)
    for solid in solids:
        if player.colliderect(solid):
            if move.y > 0:
                player.bottom = solid.top
            elif move.y < 0:
                player.top = solid.bottom
            pos.y = player.y
            player_vel = 0

    # screen edges
    clamped = player.clamp(screen.get_rect())
    if clamped.x != player.x:
        player.x = clamped.x
        pos.x = player.x

    if clamped.y != player.y:
        player.y = clamped.y
        pos.y = player.y
        player_vel = 0

    # if player.left <= 0:
    #     player.left = 0

    # if player.right >= width:
    #     player.right = width

    # if player.top <= 0:
    #     player.top = 0

    # if player.bottom >= height:
    #     player.bottom = height

    # recording
    recording.append(player.topleft)

    for ghost in ghosts:
        ghost_pos = ghost[min(frame,len(ghost)-1)]
        pygame.draw.rect(screen,('red'),(*ghost_pos,player_width,player_height))

    for draw in drawing:
        pygame.draw.rect(screen,('black'),(*draw,10,10))


        # test
        # if key[pygame.K_1]:
        #     print('Sargam pressed 1')

    frame += 1

    pygame.draw.rect(screen,('blue'),player)
    pygame.draw.rect(screen,('black'),(*mouse_pos,10,10))


    on_ground = any(player.move(0,1).colliderect(s) for s in solids)
    pygame.draw.rect(screen, 'green' if on_ground else 'black', ground_rect)
    pygame.display.update()

pygame.quit()
sys.exit()