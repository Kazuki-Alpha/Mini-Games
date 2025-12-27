import pygame
import os
import time
import random
pygame.font.init()
HIGHSCORE_FILE = "highscore.txt"


PLAYER_WIDTH = 60
PLAYER_HEIGHT = 80
PLAYER_VEL = 5
STAR_WIDTH = 70
STAR_HEIGHT = 50
STAR_VEL = 7

stars = []
star_images = {}

class Rock:
    def __init__(self, x, y, width, height, image):
        self.rect = pygame.Rect(x, y, width, height)
        self.image = image

WIDTH, HEIGHT = 1000, 800
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Dodge")

image1 = pygame.transform.scale(pygame.image.load("Spaces.jpg"), (WIDTH, HEIGHT))
image2 = pygame.image.load("spaceship.png")
image2 = pygame.transform.scale(image2 , (PLAYER_WIDTH,PLAYER_HEIGHT))

ROCK_IMGS = [
    pygame.transform.scale(
        pygame.image.load("rock1.png"),
        (STAR_WIDTH, STAR_HEIGHT)
    ),
    pygame.transform.scale(
        pygame.image.load("rock2.png"),
        (STAR_WIDTH, STAR_HEIGHT)
    ),
    pygame.transform.scale(
        pygame.image.load("rock3.png"),
        (STAR_WIDTH, STAR_HEIGHT)
    ),
    pygame.transform.scale(
        pygame.image.load("rock4.png"),
        (STAR_WIDTH, STAR_HEIGHT)
    )
]



FONT = pygame.font.SysFont("comicsans", 25)

high_score = 0
if os.path.exists(HIGHSCORE_FILE):
    with open(HIGHSCORE_FILE, "r") as f:
        content = f.read().strip()
        if content != "":
            high_score = float(content)



def draw(player , elapsed_time, stars):
    WIN.blit(image1, (0, 0))

    time_text = FONT.render(f"Time: {round(elapsed_time)}s", True, (255, 255, 255))
    WIN.blit(time_text, (10,10))

    WIN.blit(image2, (player.x, player.y))

    for rock in stars:
        WIN.blit(rock.image, (rock.rect.x, rock.rect.y))

    pygame.display.update()


def main():
    running = True
    global high_score

    player = image2.get_rect()
    player.midbottom = (WIDTH // 2, HEIGHT - 10)

    clock = pygame.time.Clock()
    start_time = time.time()
    elapsed_time = 0

    star_add_increment = 2000
    star_count = 0
    hit = False

    while running:
        star_count += clock.tick(60)
        elapsed_time = time.time() - start_time

        if star_count >= star_add_increment:
            for _ in range(3):
                star_x = random.randint(0, WIDTH - STAR_WIDTH)
                rock = Rock(star_x, -STAR_HEIGHT, STAR_WIDTH, STAR_HEIGHT, random.choice(ROCK_IMGS))
                stars.append(rock)

            star_add_increment = max(200, star_add_increment - 50)
            star_count = 0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] and player.x - PLAYER_VEL >= 0:
            player.x -= PLAYER_VEL
        if keys[pygame.K_s] and player.x + PLAYER_VEL + player.width <= WIDTH:
            player.x += PLAYER_VEL

        for rock in stars[:]:
            rock.rect.y += STAR_VEL
            if rock.rect.y > HEIGHT:
                stars.remove(rock)
            elif rock.rect.colliderect(player):
                stars.remove(rock)
                hit = True
                break

        if hit:
            if elapsed_time > high_score:
                high_score = elapsed_time
                with open(HIGHSCORE_FILE, "w") as f:
                    f.write(str(high_score))

            WIN.blit(image1, (0, 0))

            score_text = FONT.render(
                f"You survived {round(elapsed_time)} seconds",
                True,
                'red'
            )

            high_score_text = FONT.render(
                f"Best Time: {round(high_score)} seconds",
                True,
                (255, 215, 0)
            )

            WIN.blit(
                score_text,
                (WIDTH // 2 - score_text.get_width() // 2,
                 HEIGHT // 2 - score_text.get_height())
            )

            WIN.blit(
                high_score_text,
                (WIDTH // 2 - high_score_text.get_width() // 2,
                 HEIGHT // 2 + 10)
            )

            pygame.display.update()
            pygame.time.delay(5000)
            break

        draw(player, elapsed_time, stars)
    pygame.quit()

if __name__ == "__main__":
    main()