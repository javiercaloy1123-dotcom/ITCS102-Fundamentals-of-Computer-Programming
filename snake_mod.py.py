# ============================================================
#  SNAKE GAME (pygame)
#  Arrow keys or WASD to move. Eat the food, don't hit yourself.
#  Run it:  python snake_game.py   (inside your activated venv)
# ============================================================
import random
import pygame

# ============================================================
#  PART 1: GAME SETTINGS  (safe to change: start here!)
# ============================================================
GAME_TITLE = "Caloy'S SNAKE"
CELL_SIZE = 25           # size of one square, in pixels
GRID_WIDTH = 24          # how many squares across
GRID_HEIGHT = 18       
SPEED = 15              
START_LENGTH = 10      
POINTS_PER_FOOD = 50    
GROW_PER_FOOD = 1       
WALLS_KILL = False       

# Colors are (red, green, blue), each from 0 to 255
BACKGROUND_COLOR = (0, 255, 255)
GRID_COLOR = (32, 38, 56)
SNAKE_COLOR = (150, 255, 50)
HEAD_COLOR = (50, 150, 80)
FOOD_COLOR = (235, 80, 80)
TEXT_COLOR = (0, 0, 0)

# ============================================================
#  PART 2: SETUP
# ============================================================
pygame.init()
WIDTH = CELL_SIZE * GRID_WIDTH
HEIGHT = CELL_SIZE * GRID_HEIGHT
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(GAME_TITLE)
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)


# ============================================================
#  PART 3: FUNCTIONS
# ============================================================
def new_game():
    """Return a fresh snake, direction, food, score and growth counter."""
    start_x = GRID_WIDTH // 2
    start_y = GRID_HEIGHT // 2
    snake = []
    for i in range(START_LENGTH):
        snake.append((start_x - i, start_y))   
    direction = (1, 0)                          
    food = place_food(snake)
    return snake, direction, food, 0, 0


def place_food(snake):
    """Pick a random empty square for the food."""
    while True:
        spot = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
        if spot not in snake:
            return spot


def draw_square(position, color):
    """Draw one grid square at (x, y) grid position."""
    x, y = position
    rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
    pygame.draw.rect(screen, color, rect, border_radius=5)


def draw_text(text, y):
    """Draw text centered across the screen at height y."""
    image = font.render(text, True, TEXT_COLOR)
    screen.blit(image, (WIDTH // 2 - image.get_width() // 2, y))


def draw_game(snake, food, score):
    """Draw the background, grid, food, snake and score."""
    screen.fill(BACKGROUND_COLOR)
    for x in range(0, WIDTH, CELL_SIZE):                 # grid lines
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))

    # C. Round food
    center = (food[0] * CELL_SIZE + CELL_SIZE // 2, food[1] * CELL_SIZE + CELL_SIZE // 2)
    pygame.draw.circle(screen, FOOD_COLOR, center, CELL_SIZE // 2)

    for part in snake[1:]:
        draw_square(part, SNAKE_COLOR)
    draw_square(snake[0], HEAD_COLOR)
    draw_text("Score: " + str(score), 10)


# ============================================================
#  PART 4: THE GAME LOOP  (events -> update -> draw)
# ============================================================
INITIAL_SPEED = SPEED
snake, direction, food, score, grow = new_game()
high_score = 0
game_over = False
running = True

while running:
    # ---- 1. EVENTS: read the keyboard ----
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if game_over:
                if event.key == pygame.K_r:                  # R = play again
                    SPEED = INITIAL_SPEED
                    snake, direction, food, score, grow = new_game()
                    game_over = False
                elif event.key == pygame.K_q:                # Q = quit
                    running = False
            # A. W A S D keys
            elif event.key in (pygame.K_UP, pygame.K_w) and direction != (0, 1):
                direction = (0, -1)
            elif event.key in (pygame.K_DOWN, pygame.K_s) and direction != (0, -1):
                direction = (0, 1)
            elif event.key in (pygame.K_LEFT, pygame.K_a) and direction != (1, 0):
                direction = (-1, 0)
            elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != (-1, 0):
                direction = (1, 0)

    # ---- 2. UPDATE: move the snake and check what happened ----
    if not game_over:
        head_x, head_y = snake[0]
        new_head = (head_x + direction[0], head_y + direction[1])

        if WALLS_KILL:
            if new_head[0] < 0 or new_head[0] >= GRID_WIDTH or new_head[1] < 0 or new_head[1] >= GRID_HEIGHT:
                game_over = True
        else:                                                # wrap around walls
            new_head = (new_head[0] % GRID_WIDTH, new_head[1] % GRID_HEIGHT)

        if new_head in snake:                                # hit itself
            game_over = True

        if not game_over:
            snake.insert(0, new_head)                        # add the new head
            if new_head == food:                             # ate the food
                score = score + POINTS_PER_FOOD
                grow = grow + GROW_PER_FOOD
                food = place_food(snake)
                SPEED = SPEED + 1                            # B. Faster after every food
            if grow > 0:
                grow = grow - 1                              # keep the tail: snake grows
            else:
                snake.pop()                                  # remove the tail: same length

    # ---- 3. DRAW: paint the new frame ----
    draw_game(snake, food, score)

    # D. Best score
    if score > high_score:
        high_score = score
    draw_text("Best: " + str(high_score), 40)

    if game_over:
        draw_text("GAME OVER", HEIGHT // 2 - 40)
        draw_text("Score: " + str(score) + "   R = play again   Q = quit", HEIGHT // 2)
    pygame.display.flip()
    clock.tick(SPEED)

pygame.quit()