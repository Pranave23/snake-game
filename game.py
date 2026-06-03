# pyrefly: ignore [missing-import]
import pygame #for building the game
import sys #for exiting the game
pygame.init()
width, height   = 500, 500 #the width and height of the gaming window
screen = pygame.display.set_mode((width, height)) #this initializes the screen
pygame.display.set_caption("Fun Snake Game")
black, green = (0,0,0), (0,255,0) #colors for the game, black and green
clock = pygame.time.Clock() #this ithe nitializes the clock, it keeps track of the ,or the snake moves at a lightspeed
snake_x = 250 #x-coordinate of the snake's head
snake_y = 250 #the y-coordinate of the snake's head
snake_speed = 20 #the speed at which the snake moves
change_x = snake_speed
change_y = 0 #the speed in the x coordinate increases, but y stays 0 in the beginning
while True:
    #pygame.event.get() records every mouse click, key press, and other keyboard actions
    for event in pygame.event.get(): #this loop check checks everything that has happened since the last frame
        if event.type == pygame.KEYDOWN: #if user presses a key
            if event.key == pygame.K_LEFT: #left arrow
                change_x = -snake_speed
                change_y = 0
            elif event.key == pygame.K_RIGHT: #right arrow
                change_x = snake_speed
                change_y = 0
            elif event.key == pygame.K_UP: #up arrow
                change_x = 0
                change_y = -snake_speed
            elif event.key == pygame.K_DOWN: #down arrow
                change_x = 0
                change_y = snake_speed

        if event.type == pygame.QUIT: #if the uses presses the 'x' button, the game ends
            pygame.quit()
            sys.exit()
    # Automatically move the snake based on current direction
    snake_x += change_x
    snake_y += change_y

    screen.fill(black)
    
    # Use snake_x and snake_y instead of fixed numbers
    pygame.draw.rect(screen, green, pygame.Rect(snake_x, snake_y, 20, 20))
    
    pygame.display.flip() #this updates the screen to show what we've drawn
    clock.tick(10) #controls the speed of the game, 10 frames per second to keep it playable




