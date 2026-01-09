# 1 - Import packages
import pygame
from pygame.locals import *
import sys
from Constants import *

# 2 - Initialize the world
pygame.init()
window = pygame.display.set_mode(
    (Constants.WINDOW_WIDTH, Constants.WINDOW_HEIGHT))
clock = pygame.time.Clock()

# 3 - Loop forever
while True:
    # 4 - Check for and handle events
    for event in pygame.event.get():
        # Clicked the close button? Quit pygame and end the program
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 4 - Do any "per frame" actions

    # 5 - Clear the window
    window.fill(Constants.GRAY)

    # 6 - Draw board
    for i in range(Constants.GRID_ROWS):
        for j in range(Constants.GRID_COLUMNS):
            color = Constants.WHITE if (i + j) % 2 == 0 else Constants.BLACK
            pygame.draw.rect(window, color, (Constants.GRID_LEFT_START + (Constants.GRID_WIDTH_HEIGHT * i), Constants.GRID_TOP_START + (
                Constants.GRID_WIDTH_HEIGHT * j), Constants.GRID_WIDTH_HEIGHT, Constants.GRID_WIDTH_HEIGHT), 0)

    # 7 - Update the window
    pygame.display.update()

    # 8 - Slow things down a bit
    clock.tick(Constants.FRAMES_PER_SECOND)  # make pygame wait
