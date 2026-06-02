# pyrefly: ignore [missing-import]
import pygame #for building the game
import sys #for exiting the game
pygame.init()
width, height   = 500, 500 #the width and height of the gaming window
screen = pygame.display.set_mode((width, height)) #this initializes the screen
pygame.display.set_caption("Fun Snake Game")
black, green = (0,0,0), (0,255,0) #colors for the game, black and green
clock = pygame.time.Clock() #this initializes the clock, it keeps track of the ,or the snake moves at a lightspeed
while True:
    #pygame.event.get() records every mouse click, key press, and other keyboard actions
    for event in pygame.event.get(): #this loop check checks everything that has happened since the last frame
        if event.type == pygame.QUIT: #if the uses presses the 'x' button, the game ends
            pygame.quit()
            sys.exit()


