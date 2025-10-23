import pygame, random 

pygame.init()

WINDOW_HEIGHT = 400
WINDOW_WIDTH = 1000

display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Feed the Giraffe")

#Set FPS and Clock
FPS = 60
clock = pygame.time.Clock()

#Set Game values
PLAYER_STARTING_LIVES = 5
VELOCITY = 5
COOKIE_STARTING_VELOCITY = 5
COOKIE_ACCELERATION = 0.5
BUFFER_DISTANCE = 100

score = 0
player_lives = PLAYER_STARTING_LIVES
cookie_velocity = COOKIE_STARTING_VELOCITY

#Set Colors
GREEN = (0,255,0)
DARKGREEN = (10,50,10)
WHITE = (255,255,255)
BLACK = (0,0,0)

#Set Fonts
font = pygame.font.Font('AChildishWonders-3yY3.ttf', 32)

#Set Text
score_text = font.render("Score: " + str(score), True, GREEN, DARKGREEN)
score_rect = score_text.get_rect() 
score_rect.topleft = (10,10)

title_text = font.render("Feed the Giraffe", True, GREEN, WHITE)
title_rect = title_text.get_rect()
title_rect.centerx = WINDOW_WIDTH//2
title_rect.y = 10

lives_text = font.render("Lives: " + str(player_lives), True, GREEN, DARKGREEN)
lives_rect = lives_text.get_rect()
lives_rect.topright = (WINDOW_WIDTH - 10, 10)

game_over_text = font.render("GAMEOVER", True, GREEN, DARKGREEN)
game_over_rect = game_over_text.get_rect()
game_over_rect.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT//2)

continue_text = font.render("Press any key to play again", True, GREEN, DARKGREEN)
continue_rect = continue_text.get_rect()
continue_rect.center = (WINDOW_WIDTH//2, WINDOW_HEIGHT//2 + 32)

#Set Music
cookie_sound = pygame.mixer.Sound("Jump.wav")
miss_sound = pygame.mixer.Sound("Loss.wav")
pygame.mixer.music.load("Song.wav")

#Set Images
player_image = pygame.image.load("Giraffe.png")
player_rect = player_image.get_rect()
player_rect.left = 32
player_rect.centery = WINDOW_HEIGHT//2

cookie_image = pygame.image.load("Cookie.png")
cookie_rect = cookie_image.get_rect()
cookie_rect.x = WINDOW_WIDTH + BUFFER_DISTANCE
cookie_rect.y = random.randint(64, WINDOW_HEIGHT - 32)

#The main game loop
pygame.mixer.music.play(-1,0.0)


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #Move the Giraffe
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] and player_rect.top > 64:
        player_rect.y -= VELOCITY
    if keys[pygame.K_DOWN] and player_rect.bottom < WINDOW_HEIGHT:
        player_rect.y += VELOCITY

    #Move the cookie
    if cookie_rect.x < 0:
        #Player misses the coin
        player_lives -= 1
        miss_sound.play()
        cookie_rect.x = WINDOW_WIDTH + BUFFER_DISTANCE
        cookie_rect.y = random.randint(64, WINDOW_HEIGHT - 32)
    else:
        cookie_rect.x -= cookie_velocity
    
    #Check Collisions
    if player_rect.colliderect(cookie_rect):
        score += 1
        cookie_sound.play()
        cookie_velocity += COOKIE_ACCELERATION
        cookie_rect.x = WINDOW_WIDTH + BUFFER_DISTANCE
        cookie_rect.y = random.randint(64, WINDOW_HEIGHT - 32)

    #Update HUD
    score_text = font.render("Score: " + str(score), True, GREEN, DARKGREEN)
    lives_text = font.render("Lives: " + str(player_lives), True, GREEN, DARKGREEN)

    #Check for Gameover
    if player_lives == 0:
        display_surface.blit(game_over_text, game_over_rect)
        display_surface.blit(continue_text, continue_rect)
        pygame.display.update()

        #Pause the game until the player presses a key
        pygame.mixer.music.stop()
        is_paused =  True
        while is_paused:
            for event in pygame.event.get():
                #The player wants to play again
                if event.type == pygame.KEYDOWN:
                    score = 0
                    player_lives = PLAYER_STARTING_LIVES
                    cookie_velocity = COOKIE_STARTING_VELOCITY
                    player_rect.y = WINDOW_HEIGHT//2
                    pygame.mixer.music.play(-1,0.0)
                    is_paused = False
                #The player quits
                if event.type == pygame.QUIT:
                    is_paused = False
                    running = False


    #Fill the display
    display_surface.fill(BLACK)

    #Blit the HUD to the screen
    display_surface.blit(score_text, score_rect)
    display_surface.blit(title_text, title_rect)
    display_surface.blit(lives_text, lives_rect)
    pygame.draw.line(display_surface, WHITE, (0,64), (WINDOW_WIDTH, 64), 2)

    #Blit Assests to screen
    display_surface.blit(player_image, player_rect)
    display_surface.blit(cookie_image, cookie_rect)

    pygame.display.update()

    #Tick the clock
    clock.tick(FPS)

pygame.quit()