
import pygame
import random
import math
import array

pygame.init()

W, H = 600, 800
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Snake Adventure 2.0")
clock = pygame.time.Clock()

# Colors
BG = (10, 20, 27)
BOARD = (20, 42, 43)
GREEN = (40, 230, 110)
DARK = (20, 145, 75)
WHITE = (255, 255, 255)
RED = (245, 55, 70)
GOLD = (255, 205, 60)
BLUE = (45, 85, 105)

font = pygame.font.SysFont(None, 32)
big = pygame.font.SysFont(None, 52)

# Sound
try:
    pygame.mixer.init()
    def make_sound(freq):
        samples = array.array("h")
        for i in range(5000):
            v = int(9000 * math.sin(
                2 * math.pi * freq * i / 22050
            ) * (1-i/5000))
            samples.append(v)
        return pygame.mixer.Sound(buffer=samples.tobytes())

    eat_sound = make_sound(750)
    over_sound = make_sound(180)
except:
    eat_sound = None
    over_sound = None

# Board
BX, BY = 20, 120
BW, BH = 560, 480
SIZE = 20

# Controls
UP = pygame.Rect(255, 625, 90, 65)
LEFT = pygame.Rect(155, 700, 90, 65)
DOWN = pygame.Rect(255, 700, 90, 65)
RIGHT = pygame.Rect(355, 700, 90, 65)

RESTART = pygame.Rect(180, 490, 240, 65)

snake = []
direction = (SIZE, 0)
food = (0, 0)
score = 0
best = 0
game_over = False

def create_food():
    while True:
        x = random.randrange(BX, BX+BW, SIZE)
        y = random.randrange(BY, BY+BH, SIZE)
        if (x, y) not in snake:
            return (x, y)

def reset():
    global snake, direction, food, score, game_over
    snake = [(280, 360), (260, 360), (240, 360)]
    direction = (SIZE, 0)
    score = 0
    game_over = False
    food = create_food()

def turn(d):
    global direction
    if d != (-direction[0], -direction[1]):
        direction = d

def control(x, y):
    if game_over:
        if RESTART.collidepoint(x, y):
            reset()
        return

    if UP.collidepoint(x, y):
        turn((0, -SIZE))
    elif DOWN.collidepoint(x, y):
        turn((0, SIZE))
    elif LEFT.collidepoint(x, y):
        turn((-SIZE, 0))
    elif RIGHT.collidepoint(x, y):
        turn((SIZE, 0))

def text(msg, x, y, f=font, color=WHITE):
    img = f.render(msg, True, color)
    screen.blit(img, (x, y))

def button(rect, label):
    pygame.draw.rect(screen, BLUE, rect, border_radius=18)
    pygame.draw.rect(screen, GREEN, rect, 2, border_radius=18)
    img = big.render(label, True, WHITE)
    screen.blit(img, img.get_rect(center=rect.center))

def draw_fruit():
    x, y = food
    pygame.draw.circle(screen, RED, (x+10, y+11), 9)
    pygame.draw.circle(screen, (255, 150, 150),
                       (x+7, y+7), 3)
    pygame.draw.line(screen, DARK,
                     (x+10, y+3), (x+13, y-3), 3)
    pygame.draw.ellipse(screen, GREEN,
                        (x+12, y-4, 10, 7))

def draw_snake():
    for i, (x, y) in enumerate(snake):
        color = GREEN if i == 0 else DARK
        pygame.draw.rect(
            screen, color,
            (x+1, y+1, SIZE-2, SIZE-2),
            border_radius=7
        )

    # Eyes
    x, y = snake[0]
    pygame.draw.circle(screen, WHITE, (x+7, y+6), 3)
    pygame.draw.circle(screen, WHITE, (x+15, y+6), 3)
    pygame.draw.circle(screen, (0, 0, 0), (x+7, y+6), 1)
    pygame.draw.circle(screen, (0, 0, 0), (x+15, y+6), 1)

reset()

running = True
move_timer = 0
touch_start = None
swipe_time = 0

while running:

    dt = clock.tick(60)
    move_timer += dt

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                turn((0, -SIZE))
            elif event.key == pygame.K_DOWN:
                turn((0, SIZE))
            elif event.key == pygame.K_LEFT:
                turn((-SIZE, 0))
            elif event.key == pygame.K_RIGHT:
                turn((SIZE, 0))
            elif event.key == pygame.K_r:
                reset()

        # Android touch
        if event.type == pygame.FINGERDOWN:
            x = int(event.x * W)
            y = int(event.y * H)
            touch_start = (x, y)
            control(x, y)

        if event.type == pygame.FINGERUP and touch_start:
            x = int(event.x * W)
            y = int(event.y * H)

            dx = x - touch_start[0]
            dy = y - touch_start[1]

            if abs(dx) > 30 or abs(dy) > 30:
                if abs(dx) > abs(dy):
                    if dx > 0:
                        turn((SIZE, 0))
                    else:
                        turn((-SIZE, 0))
                else:
                    if dy > 0:
                        turn((0, SIZE))
                    else:
                        turn((0, -SIZE))

            touch_start = None

        # Android mouse/tap
        if event.type == pygame.MOUSEBUTTONDOWN:
            control(*event.pos)

    # Snake movement
    if not game_over and move_timer >= 130:
        move_timer = 0

        hx, hy = snake[0]
        head = (hx + direction[0], hy + direction[1])

        eating = head == food
        body = snake if eating else snake[:-1]

        if (
            head[0] < BX or head[0] >= BX+BW or
            head[1] < BY or head[1] >= BY+BH or
            head in body
        ):
            game_over = True
            if over_sound:
                over_sound.play()
        else:
            snake.insert(0, head)

            if eating:
                score += 10
                best = max(best, score)
                food = create_food()

                if eat_sound:
                    eat_sound.play()
            else:
                snake.pop()

    # Screen
    screen.fill(BG)

    text("SNAKE ADVENTURE", 125, 25, big, GREEN)
    text("SCORE: " + str(score), 25, 78)
    text("BEST: " + str(best), 400, 78, font, GOLD)

    pygame.draw.rect(
        screen, BOARD,
        (BX, BY, BW, BH),
        border_radius=15
    )

    pygame.draw.rect(
        screen, GREEN,
        (BX, BY, BW, BH),
        3, border_radius=15
    )

    draw_fruit()
    draw_snake()

    # Controls
    button(UP, "^")
    button(LEFT, "<")
    button(DOWN, "v")
    button(RIGHT, ">")

    if game_over:
        text("GAME OVER!", 195, 420, big, RED)
        button(RESTART, "RESTART")

    pygame.display.flip()

pygame.quit()
