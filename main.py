import sys
import random
import pygame
pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("ITS2 Asteroids Destroyer Midterm Laboratory Exam")
font = pygame.font.SysFont("Arial", 40)
clock = pygame.time.Clock()

show_menu = True
show_start = False
show_instructions = False
game_over = False

spaceship_x = 350
spaceship_y = 500

asteroids_speed = 3
velocity = 7

life = 3

bullets = []
bullets_speed = 5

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

button_start = pygame.Rect(170, 300, 450, 50)
button_start_color = (0, 0, 0)

button_instructions = pygame.Rect(250, 370, 300, 50)
button_instructions_color = (0, 0, 0)

button_back = pygame.Rect(270, 460, 250, 50)
button_back_color = (0, 0, 0)

text_title_font = pygame.font.Font('Fonts/Menu_font.ttf', 120)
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

asteroids_surface = pygame.image.load('images/Asteroids.png').convert_alpha()
asteroids_surface1 = pygame.transform.scale(asteroids_surface, (50, 70))
asteroids_surface2 = pygame.transform.scale(asteroids_surface, (50, 70))
asteroids_surface3 = pygame.transform.scale(asteroids_surface, (50, 70))
asteroids_surface4 = pygame.transform.scale(asteroids_surface, (50, 70))
asteroids_width, asteroids_height = asteroids_surface.get_size()
asteroids_rect = pygame.Rect(
    random.randint(0,800 - asteroids_width),
    random.randint(0,600 - asteroids_height),
    asteroids_width,
    asteroids_height
)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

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

        if event.type == pygame.MOUSEBUTTONDOWN:
            if button_start.collidepoint(event.pos):
                show_menu = False
                show_start = True

        if event.type == pygame.MOUSEBUTTONDOWN:
            if button_instructions.collidepoint(event.pos):
                show_menu = False
                show_instructions = True

        if event.type == pygame.MOUSEBUTTONDOWN:
            if button_back.collidepoint(event.pos):
                show_instructions = False
                show_menu = True

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                new_bullet = bullets_surface.get_rect()
                new_bullet.midbottom = spaceship_rect.midtop
                bullets.append(new_bullet)

    if show_start:
        key = pygame.key.get_pressed()
        if key[pygame.K_LEFT]:
            spaceship_x -= velocity
        if key[pygame.K_RIGHT]:
            spaceship_x += velocity

        spaceship_rect.topleft = (spaceship_x, spaceship_y)

        if spaceship_rect.left <= 0:
            spaceship_x = 0
        if spaceship_rect.right >= 800:
            spaceship_x = 800 - spaceship_rect.width

        asteroids_rect.y += asteroids_speed

        if asteroids_rect.colliderect(spaceship_rect):
            life -= 1
            asteroids_rect.x = random.randint(0, 800 - asteroids_rect.width)
            asteroids_rect.y = 0

        if asteroids_rect.bottom > 600:
            asteroids_rect.x = random.randint(0, 800 - asteroids_rect.width)
            asteroids_rect.y = 0

        for bullet in bullets:
            bullet.y -= bullets_speed

        bullets = [bullet for bullet in bullets if bullet.bottom > 0]

    screen.fill((255, 255, 255))

    if show_menu:
        screen.blit(menu_background_surface, (0, 0))
        screen.blit(text_title_render, (120, 170))
        pygame.draw.rect(screen, button_start_color, button_start)
        screen.blit(text_start_render, text_rect_start)
        pygame.draw.rect(screen, button_instructions_color, button_instructions)
        screen.blit(text_instructions_render, text_rect_instructions)

    if show_instructions:
        screen.blit(menu_background_surface, (0, 0))
        screen.blit(text_instructions_title_render, (40, 120))
        screen.blit(text_game_instruction1_render, (100, 250))
        screen.blit(text_game_instruction2_render, (100, 350))
        pygame.draw.rect(screen, button_back_color, button_back)
        screen.blit(text_back_render, text_rect_back)

    if show_start:
        screen.blit(game_background_surface, (0, 0))
        text_life = font.render("LIFE: " + str(life), True, (255, 255, 255))
        screen.blit(asteroids_surface, asteroids_rect)
        screen.blit(asteroids_surface1, asteroids_rect)
        screen.blit(asteroids_surface2, asteroids_rect)
        screen.blit(spaceship_surface, spaceship_rect)
        screen.blit(text_life, (20, 10))
        for bullet in bullets:
            screen.blit(bullets_surface, bullet)

    pygame.display.update()
    clock.tick(60)