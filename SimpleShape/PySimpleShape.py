# 1 - Import packages
import pygame
from pygame.locals import *
import sys

# 2 - Define contstans
WINDOW_WIDTH = 640
WINDOW_HEIGHT = 480
CENTER_X = WINDOW_WIDTH / 2
CENTER_Y = WINDOW_HEIGHT / 2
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

    # 8 - Draw square box with lines
    pygame.draw.line(window, BLUE, (CENTER_X, CENTER_Y),
                     (CENTER_X + 40, CENTER_Y), 4)
    pygame.draw.line(window, BLUE, (CENTER_X, CENTER_Y),
                     (CENTER_X, CENTER_Y + 40), 4)
    pygame.draw.line(window, BLUE, (CENTER_X, CENTER_Y + 40),
                     (CENTER_X + 40, CENTER_Y + 40), 4)
    pygame.draw.line(window, BLUE, (CENTER_X + 40, CENTER_Y),
                     (CENTER_X + 40, CENTER_Y + 40), 4)

    # 9 - Draw square box with rect
    pygame.draw.rect(window, RED, (CENTER_X - 40, CENTER_Y - 40, 40, 40), 4)
    pygame.draw.rect(window, RED, (CENTER_X - 40, CENTER_Y + 40, 40, 40), 4)
    pygame.draw.rect(window, RED, (CENTER_X + 40, CENTER_Y - 40, 40, 40), 4)
    pygame.draw.rect(window, RED, (CENTER_X + 40, CENTER_Y + 40, 40, 40), 4)

    # 10 - Update the window
    pygame.display.update()

    # 11 - Slow things down a bit
    clock.tick(FRAMES_PER_SECOND)  # make pygame wait
