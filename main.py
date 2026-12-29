import pygame

pygame.init()

width,height = 800, 600

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Reset Button')

# player
player = pygame.Rect(400,300,30,30)
speed = 300

# ghost
ghost, recording = [],[]

# fixed fps
clock = pygame.time.Clock()


running = True

while running:
    dt = clock.tick(60)/1000
    dt = min(dt,0.5)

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
            ghost.append(recording)
            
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


        # test
        # if key[pygame.K_1]:
        #     print('Sargam pressed 1')

    pygame.draw.rect(screen,('blue'),player)
    pygame.display.update()