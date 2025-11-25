import pygame
import random

pygame.init()

# Window
WIDTH = 400
HEIGHT = 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird Clone - College Project")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 150, 255)
GREEN = (0, 200, 0)
RED = (255, 50, 50)
BLACK = (0, 0, 0)

# Bird properties
bird_x = 50
bird_y = 300
bird_radius = 15
gravity = 0.6
velocity = 0
jump_power = -10

# Pipe properties
pipe_width = 60
pipe_gap = 150
pipe_x = WIDTH
pipe_height = random.randint(100, 400)

# Score
score = 0
font = pygame.font.SysFont("Arial", 30)

clock = pygame.time.Clock()


def draw_window():
    WIN.fill(BLUE)

    # Bird
    pygame.draw.circle(WIN, RED, (bird_x, int(bird_y)), bird_radius)

    # Pipes
    pygame.draw.rect(WIN, GREEN, (pipe_x, 0, pipe_width, pipe_height))
    pygame.draw.rect(WIN, GREEN, (pipe_x, pipe_height + pipe_gap, pipe_width, HEIGHT))

    # Score
    score_text = font.render("Score: " + str(score), True, WHITE)
    WIN.blit(score_text, (10, 10))

    pygame.display.update()


running = True
game_over = False

while running:
    clock.tick(30)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                velocity = jump_power
            if event.key == pygame.K_r and game_over:
                # Reset game
                bird_y = 300
                velocity = 0
                pipe_x = WIDTH
                pipe_height = random.randint(100, 400)
                score = 0
                game_over = False

    if not game_over:
        # Bird physics
        velocity += gravity
        bird_y += velocity

        # Move pipes
        pipe_x -= 5

        # Pipe reposition
        if pipe_x < -pipe_width:
            pipe_x = WIDTH
            pipe_height = random.randint(100, 400)
            score += 1

        # Collision with pipes
        if (bird_x + bird_radius > pipe_x and bird_x - bird_radius < pipe_x + pipe_width):
            if bird_y - bird_radius < pipe_height or bird_y + bird_radius > pipe_height + pipe_gap:
                game_over = True

        # Collision with ground/ceiling
        if bird_y <= 0 or bird_y >= HEIGHT:
            game_over = True

    else:
        # Game over screen
        WIN.fill(BLACK)
        text1 = font.render("GAME OVER!", True, WHITE)
        text2 = font.render("Score: " + str(score), True, WHITE)
        text3 = font.render("Press R to Restart", True, WHITE)

        WIN.blit(text1, (120, 200))
        WIN.blit(text2, (150, 260))
        WIN.blit(text3, (90, 320))

        pygame.display.update()

    draw_window()

pygame.quit()
