import pygame
import sys

pygame.init()

width,height = 800, 600

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Reset Button')
pygame.mouse.set_visible(False)


# player
player_width,player_height = 44,66
player = pygame.Rect(400,300,player_width,player_height)
speed = 200
facing_left = False


#  importing images
idle = pygame.image.load("assets/idle.png").convert_alpha()
walk = pygame.image.load("assets/walk.png").convert_alpha()
jump = pygame.image.load("assets/jump.png").convert_alpha()
fall = pygame.image.load("assets/fall.png").convert_alpha()

c_idle = pygame.image.load("assets/c_idle.png").convert_alpha()
c_walk = pygame.image.load("assets/c_walk.png").convert_alpha()
c_jump = pygame.image.load("assets/c_jump.png").convert_alpha()
c_fall = pygame.image.load("assets/c_fall.png").convert_alpha()

# transform
idle = pygame.transform.scale(idle,(64,66))
walk = pygame.transform.scale(walk,(64,66))
jump = pygame.transform.scale(jump,(64,66))
fall = pygame.transform.scale(fall,(64,66))

half = walk.get_width() // 2
h = walk.get_height()

walk_1 = walk.subsurface((0,0, half, h))
walk_2 = walk.subsurface((half,0,half,h))

walk_frames = [pygame.transform.scale(f, (64,66)) for f in (walk_1, walk_2)]

# rect
idle_rect = idle.get_rect(center=(player.center))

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
on_ground = False

ground_rect = pygame.Rect(0,3*height/4,width,20)
# color_palatte
colors = ['red','blue','green','violet','white','black']
counter = 0
# obstacles
rect_1 = pygame.Rect(300,400,100,20)
rect_2 = pygame.Rect(20,height/2,100,20)
rect_3 = pygame.Rect(50,250,20,100)
rect_4 = pygame.Rect(390,200,100,100)

solids = [ground_rect,rect_1,rect_2,rect_3,rect_4]

# button
button_rect = pygame.Rect(7*width/8, height/2,80,40)
button_pressed = False

def screen_draw(img,facing_left,player):
    img_display = img
    if facing_left:
        img_display = pygame.transform.flip(img_display,True,False)

    img_display_rect = img_display.get_rect(center=(player.center))
    screen.blit(img_display,img_display_rect)

    pass


running = True

while running:
    dt = clock.tick(60)/1000
    dt = min(dt,0.05)

    mouse_pos = pygame.mouse.get_pos()
    idle_rect = idle.get_rect(center=(player.center))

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
        facing_left = True

    if key[pygame.K_d] or key[pygame.K_RIGHT]:
        move.x += speed * dt
        facing_left = False

    if key[pygame.K_f]:
        if pygame.math.Vector2(player.center).distance_to(button_rect.center) < 100:
            button_pressed = True
        else:
            button_pressed = False
    else:
        button_pressed = False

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
        pygame.draw.rect(screen,'black',solid)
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

    # recording
    recording.append(player.topleft)

    for i, ghost in enumerate(ghosts):
        ghost_pos = ghost[min(frame,len(ghost)-1)]
        color = colors[i % len(colors)]
        pygame.draw.rect(screen, color,(*ghost_pos, player_width, player_height))

    for draw in drawing:
        pygame.draw.rect(screen,('black'),(*draw,10,10))


        # test
        # if key[pygame.K_1]:
        #     print('Sargam pressed 1')

    frame += 1

    # player drawing
    if on_ground:

        if key[pygame.K_a] or key[pygame.K_d]:
            img = walk_frames[(frame // 10) % 2]
            screen_draw(img, facing_left, player)
        else:
            screen_draw(idle,facing_left,player)

    else:
        if player_vel <= -1:
            screen_draw(jump,facing_left,player)
        if player_vel > 20:
            screen_draw(fall,facing_left,player)

    print(on_ground)

    


    # player hitbox
    # pygame.draw.rect(screen,('grey'),player)
    pygame.draw.rect(screen,('black'),(*mouse_pos,10,10))


    on_ground = any(player.move(0,1).colliderect(s) for s in solids)
    pygame.draw.rect(screen, 'blue' if on_ground else 'black', ground_rect)
    pygame.draw.rect(screen,'green' if button_pressed else 'red',button_rect)

    # TEST AREA
    # print(f"{facing_left}")
    # print(player_vel)

    pygame.display.update()

pygame.quit()
sys.exit()