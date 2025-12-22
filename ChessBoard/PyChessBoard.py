# 1 - Import packages
import pygame
from pygame.locals import *
import sys

# 2 - Define contstans
WINDOW_WIDTH = 640
WINDOW_HEIGHT = 480
FRAMES_PER_SECOND = 30
GRAY = (230, 230, 230)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
TEAL = (0, 255, 255)
PURPLE = (255, 0, 255)
GRID_TOP_START = 40
GRID_LEFT_START = 40
GRID_ROWS = 8
GRID_COLUMNS = 8
GRID_WIDTH_HEIGHT = 40

# 3 - Initialize the world
pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()

# 4 - Loop forever
while True:
    # 5 - Check for and handle events
    for event in pygame.event.get():
        # Clicked the close button? Quit pygame and end the program
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 6 - Do any "per frame" actions

    # 7 - Clear the window
    window.fill(GRAY)

    # 8 - Draw board
    index = 0
    for i in range(GRID_ROWS):
        for j in range(GRID_COLUMNS):
            color = WHITE if (i + j) % 2 == 0 else BLACK
            pygame.draw.rect(window, color, (GRID_LEFT_START + (GRID_WIDTH_HEIGHT * i), GRID_TOP_START + (
                GRID_WIDTH_HEIGHT * j), GRID_WIDTH_HEIGHT, GRID_WIDTH_HEIGHT), 0)

    # 10 - Update the window
    pygame.display.update()

    # 11 - Slow things down a bit
    clock.tick(FRAMES_PER_SECOND)  # make pygame wait
