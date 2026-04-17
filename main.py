import random
import pygame
pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("ITS2 Asteroids Destroyer Midterm Laboratory Exam")
font = pygame.font.SysFont("Arial", 40)
clock = pygame.time.Clock()

show_menu = True
show_start = False
show_instructions = False
game_over = False

spaceship_x = 350
spaceship_y = 470

asteroids = []
asteroids_speed = 3
velocity = 7

life = 3
score = 0
high_score = 0

bullets = []
bullets_speed = 5

# MUSIC
shoot_sound = pygame.mixer.Sound('Sounds/Shoot.mp3')
explosion_sound = pygame.mixer.Sound('Sounds/Explosion.mp3')
background_sound = pygame.mixer.Sound('Sounds/Background.mp3')

# IMAGES
menu_background_surface = pygame.image.load('images/Menu_background.png').convert_alpha()
menu_background_surface = pygame.transform.scale(menu_background_surface, (800, 600))

game_background_surface = pygame.image.load('images/Game_background.png').convert_alpha()
game_background_surface = pygame.transform.scale(game_background_surface, (800, 600))
game_react = game_background_surface.get_rect()

spaceship_surface = pygame.image.load('images/Spaceship.png').convert_alpha()
spaceship_surface = pygame.transform.scale(spaceship_surface, (70, 70))
spaceship_rect = spaceship_surface.get_rect()

bullets_surface = pygame.image.load('images/Bullets.png').convert_alpha()
bullets_surface = pygame.transform.scale(bullets_surface, (40, 40))
bullets_rect = bullets_surface.get_rect()

asteroids_surface = pygame.image.load('images/Asteroids.png').convert_alpha()
asteroids_surface = pygame.transform.scale(asteroids_surface, (50, 70))
asteroids_width, asteroids_height = asteroids_surface.get_size()

# BUTTONS
button_start = pygame.Rect(170, 300, 450, 50)
button_start_color = (0, 0, 0)

button_instructions = pygame.Rect(250, 370, 300, 50)
button_instructions_color = (0, 0, 0)

button_back = pygame.Rect(270, 460, 250, 50)
button_back_color = (0, 0, 0)

# TEXT
text_title_font = pygame.font.Font('Fonts/Menu_font.ttf', 150)
text_title_render = text_title_font.render("ASTEROIDS", True, (100, 255, 200))

text_instructions_title_font = pygame.font.Font('Fonts/Menu_font.ttf', 80)
text_instructions_title_render = text_instructions_title_font.render("Game Instructions", True, (100, 255, 200))

text_start_font = pygame.font.Font('Fonts/Menu_font.ttf', 30)
text_start_render = text_start_font.render("Click the button to Start", True, (255, 255, 255))
text_rect_start = text_start_render.get_rect(center=button_start.center )

text_instructions_font = pygame.font.Font('Fonts/Menu_font.ttf', 30)
text_instructions_render = text_instructions_font.render("Game Instructions", True, (255, 255, 255))
text_rect_instructions = text_instructions_render.get_rect(center=button_instructions.center )

text_back_font = pygame.font.Font('Fonts/Menu_font.ttf', 30)
text_back_render = text_back_font.render("Back", True, (255, 255, 255))
text_rect_back = text_back_render.get_rect(center=button_back.center )

text_game_instructions1_font = pygame.font.Font('Fonts/Menu_font.ttf', 50)
text_game_instruction1_render = text_game_instructions1_font.render(" Use ARROW KEYS TO MOVE ", True, (255, 255, 255))
text_game_instruction2_font = pygame.font.Font('Fonts/Menu_font.ttf', 50)
text_game_instruction2_render = text_game_instruction2_font.render(" PRESS SPACE TO SHOOT", True, (255, 255, 255))

text_game_over_font = pygame.font.Font('Fonts/Menu_font.ttf', 150)
text_game_over_render = text_game_over_font.render("GAME OVER", True, (100, 255, 200))

text_restart_font = pygame.font.Font('Fonts/Menu_font.ttf', 60)
text_restart_render = text_restart_font.render("PRESS R TO RESTART", True, (255, 255, 255))

text_arrow_left = font.render("<-----", True, (255, 255, 255))
text_arrow_right = font.render("----->", True, (255, 255, 255))
text_font = pygame.font.SysFont("Arial", 30)
text_game_instructions = text_font.render(" PRESS SPACE TO SHOOT", True,(255, 255, 255))

# ASTEROIDS RANDOMIZER
for i in range(6):
    asteroid = pygame.Rect(
        random.randint(0, 800 - asteroids_width),
        random.randint(-600, 0),
        asteroids_width,
        asteroids_height
    )
    asteroids.append(asteroid)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # HOVER BUTTONS
        if event.type == pygame.MOUSEMOTION:
            if button_start.collidepoint(event.pos):
                button_start_color = (200, 50, 100)
            else:
                button_start_color = (0, 0, 0)

        if event.type == pygame.MOUSEMOTION:
            if button_instructions.collidepoint(event.pos):
                button_instructions_color = (200, 50, 100)
            else:
                button_instructions_color = (0, 0, 0)

        if event.type == pygame.MOUSEMOTION:
            if button_back.collidepoint(event.pos):
                button_back_color = (200, 50, 100)
            else:
                button_back_color = (0, 0, 0)

        # BUTTON FUNCTIONS
        if event.type == pygame.MOUSEBUTTONDOWN:
            if button_start.collidepoint(event.pos):
                show_menu = False
                show_start = True
                background_sound.stop()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if button_instructions.collidepoint(event.pos):
                show_menu = False
                show_instructions = True

        if event.type == pygame.MOUSEBUTTONDOWN:
            if button_back.collidepoint(event.pos):
                show_instructions = False
                show_menu = True

        # SHOOT FUNCTION
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                new_bullet = bullets_surface.get_rect()
                new_bullet.midbottom = spaceship_rect.midtop
                bullets.append(new_bullet)
                shoot_sound.play()

        # RESTART
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and game_over:
                game_over = False
                show_start = True

                life = 3
                score = 0

                spaceship_x = 350
                spaceship_y = 450

                asteroids_speed = 3

                bullets.clear()

                asteroids.clear()

                for i in range(6):
                    new_asteroid = pygame.Rect(
                        random.randint(0, 800 - asteroids_width),
                        random.randint(-600, 0),
                        asteroids_width,
                        asteroids_height
                    )
                    asteroids.append(new_asteroid)

    if show_start:
        # SPACESHIP MOVEMENT
        key = pygame.key.get_pressed()
        if key[pygame.K_LEFT]:
            spaceship_x -= velocity
        if key[pygame.K_RIGHT]:
            spaceship_x += velocity

        spaceship_rect.topleft = (spaceship_x, spaceship_y)

        # SPACESHIP SCREEN BOUNDARY
        if spaceship_rect.left <= 0:
            spaceship_x = 0
        if spaceship_rect.right >= 800:
            spaceship_x = 800 - spaceship_rect.width

        # ASTEROIDS MOVING TOWARD THE SPACESHIP
        for asteroid in asteroids:
            asteroid.y += asteroids_speed

            if asteroids.index(asteroid) % 3 == 0:
                if asteroid.centerx < spaceship_rect.centerx:
                    asteroid.x += 2
                elif asteroid.centerx > spaceship_rect.centerx:
                    asteroid.x -= 2

        # ASTEROIDS COLLISION DETECTION TO SPACESHIP
        for asteroid in asteroids:
            if asteroid.colliderect(spaceship_rect):
                life -= 1
                asteroid.x = random.randint(0, 800 - asteroids_width)
                asteroid.y = random.randint(-100, -40)

            if asteroid.top > 600:
                asteroid.x = random.randint(0, 800 - asteroids_width)
                asteroid.y = random.randint(-100, -40)

            # INCREASE DIFFICULTY OVERTIME
            if score == 100:
                asteroids_speed = 4
            if score == 300:
                asteroids_speed = 5
            if score == 500:
                asteroids_speed = 6

        # BULLET FUNCTION
        for bullet in bullets:
            bullet.y -= bullets_speed

        bullets = [bullet for bullet in bullets if bullet.bottom > 0]

        # BULLET COLLISION DETECTION TO ASTEROID
        for asteroid in asteroids:
            for bullet in bullets:
                if bullet.colliderect(asteroid):
                    bullets.remove(bullet)
                    asteroid.x = random.randint(0, 800 - asteroids_width)
                    asteroid.y = random.randint(-100, -40)
                    score += 10
                    explosion_sound.play()

        # SCORE FUNCTION
        if score > high_score:
            high_score = score

        # LIFE FUNCTION
        if life <= 0:
            game_over = True
            show_start = False

    screen.fill((255, 255, 255))

    # RENDERING THE MENU
    if show_menu:
        screen.blit(menu_background_surface, (0, 0))
        screen.blit(text_title_render, (70, 150))
        pygame.draw.rect(screen, button_start_color, button_start)
        screen.blit(text_start_render, text_rect_start)
        pygame.draw.rect(screen, button_instructions_color, button_instructions)
        screen.blit(text_instructions_render, text_rect_instructions)
        background_sound.play()

    # RENDERING THE INSTRUCTIONS
    if show_instructions:
        screen.blit(menu_background_surface, (0, 0))
        screen.blit(text_instructions_title_render, (40, 120))
        screen.blit(text_game_instruction1_render, (100, 250))
        screen.blit(text_game_instruction2_render, (100, 350))
        pygame.draw.rect(screen, button_back_color, button_back)
        screen.blit(text_back_render, text_rect_back)

    # RENDERING THE GAME STATE
    if show_start:
        screen.blit(game_background_surface, (0, 0))
        text_life = font.render("LIFE: " + str(life), True, (255, 255, 255))
        text_score = font.render("SCORE: " + str(score), True, (255, 255, 255))
        text_high_score = font.render("High Score: " + str(high_score), True, (255, 255, 255))
        screen.blit(spaceship_surface, spaceship_rect)
        screen.blit(text_life, (20, 10))
        screen.blit(text_score, (20, 60))
        screen.blit(text_high_score, (550, 10))
        screen.blit(text_arrow_left, (150, 550))
        screen.blit(text_arrow_right, (250, 550))
        screen.blit(text_game_instructions, (400, 550))

        for asteroid in asteroids:
            screen.blit(asteroids_surface, asteroid)
        for bullet in bullets:
            screen.blit(bullets_surface, bullet)

    # RENDERING THE GAME OVER STATE
    if game_over:
        screen.blit(game_background_surface, (0, 0))
        screen.blit(text_game_over_render, (50, 90))
        text_font = pygame.font.SysFont("Arial", 60)
        text_high_score = text_font.render("High Score: " + str(high_score), True, (255, 255, 255))
        text_final_score = text_font.render("Final Score: " + str(score), True, (255, 255, 255))
        screen.blit(text_final_score, (230, 250))
        screen.blit(text_high_score, (230, 330))
        screen.blit(text_restart_render, (130, 430))

    pygame.display.update()
    clock.tick(60)