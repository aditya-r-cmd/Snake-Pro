import pygame
import random
import os

pygame.init()

WIDTH, HEIGHT = 600, 400
BLOCK = 20
SPEED = 12

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Pro")

clock = pygame.time.Clock()

BLACK = (20, 20, 20)
WHITE = (255, 255, 255)
RED = (255, 80, 80)
GREEN = (0, 180, 0)
HEAD_GREEN = (0, 255, 100)

font = pygame.font.SysFont("Arial", 25)
big_font = pygame.font.SysFont("Arial", 50)

import sys

if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

HIGHSCORE_FILE = os.path.join(BASE_DIR, "highscore.txt")

if not os.path.exists(HIGHSCORE_FILE):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write("0")


def get_highscore():
    try:
        with open(HIGHSCORE_FILE, "r") as f:
            data = f.read().strip()
            return int(data) if data else 0

    except (ValueError, FileNotFoundError):
        save_highscore(0)
        return 0


def save_highscore(score):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(score))


def draw_grid():
    for x in range(0, WIDTH, BLOCK):
        pygame.draw.line(screen, (40, 40, 40), (x, 0), (x, HEIGHT))

    for y in range(0, HEIGHT, BLOCK):
        pygame.draw.line(screen, (40, 40, 40), (0, y), (WIDTH, y))


def draw_snake(snake):
    for i, part in enumerate(snake):

        if i == len(snake) - 1:

            pygame.draw.rect(
                screen,
                HEAD_GREEN,
                (part[0], part[1], BLOCK, BLOCK),
                border_radius=4
            )

            pygame.draw.circle(
                screen,
                WHITE,
                (part[0] + 6, part[1] + 6),
                2
            )

            pygame.draw.circle(
                screen,
                WHITE,
                (part[0] + 14, part[1] + 6),
                2
            )

        else:

            pygame.draw.rect(
                screen,
                GREEN,
                (part[0], part[1], BLOCK, BLOCK),
                border_radius=3
            )


def game():

    highscore = get_highscore()

    snake = [[100, 100]]

    dx = BLOCK
    dy = 0

    score = 0

    food_x = random.randrange(0, WIDTH, BLOCK)
    food_y = random.randrange(0, HEIGHT, BLOCK)

    food_color = (
        random.randint(50, 255),
        random.randint(50, 255),
        random.randint(50, 255)
    )

    paused = False
    running = True
    game_over = False

    while running:

        while game_over:

            screen.fill(BLACK)

            text = big_font.render("GAME OVER", True, RED)
            screen.blit(text, (140, 100))

            screen.blit(
                font.render(f"Score: {score}", True, WHITE),
                (240, 180)
            )

            screen.blit(
                font.render(f"High Score: {highscore}", True, WHITE),
                (205, 220)
            )

            screen.blit(
                font.render("Press R to Restart", True, GREEN),
                (190, 280)
            )

            pygame.display.update()

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    return

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_r:
                        game()
                        return

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_p:
                    paused = not paused

                if event.key == pygame.K_LEFT and dx == 0:
                    dx = -BLOCK
                    dy = 0

                elif event.key == pygame.K_RIGHT and dx == 0:
                    dx = BLOCK
                    dy = 0

                elif event.key == pygame.K_UP and dy == 0:
                    dx = 0
                    dy = -BLOCK

                elif event.key == pygame.K_DOWN and dy == 0:
                    dx = 0
                    dy = BLOCK

        if paused:

            screen.fill(BLACK)

            pause_text = big_font.render(
                "PAUSED",
                True,
                WHITE
            )

            screen.blit(pause_text, (190, 160))

            pygame.display.update()
            clock.tick(5)
            continue

        head_x = snake[-1][0] + dx
        head_y = snake[-1][1] + dy

        if (
            head_x < 0
            or head_x >= WIDTH
            or head_y < 0
            or head_y >= HEIGHT
        ):
            game_over = True

        new_head = [head_x, head_y]

        if new_head in snake:
            game_over = True

        snake.append(new_head)

        if head_x == food_x and head_y == food_y:

            score += 1

            if score > highscore:
                highscore = score
                save_highscore(highscore)

            food_x = random.randrange(0, WIDTH, BLOCK)
            food_y = random.randrange(0, HEIGHT, BLOCK)

            food_color = (
                random.randint(50, 255),
                random.randint(50, 255),
                random.randint(50, 255)
            )

        else:
            snake.pop(0)

        screen.fill(BLACK)

        draw_grid()

        pygame.draw.circle(
            screen,
            food_color,
            (food_x + BLOCK // 2, food_y + BLOCK // 2),
            BLOCK // 2
        )

        draw_snake(snake)

        screen.blit(
            font.render(f"Score: {score}", True, WHITE),
            (10, 10)
        )

        screen.blit(
            font.render(f"High Score: {highscore}", True, WHITE),
            (420, 10)
        )

        pygame.display.update()
        clock.tick(SPEED)

    pygame.quit()


game()