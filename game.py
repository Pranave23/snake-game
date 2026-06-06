# pyrefly: ignore [missing-import]
import pygame #for building the game
import random #for random food palcement
import sys #for exiting the game
pygame.init()
width, height   = 500, 500 #the width and height of the gaming window
screen = pygame.display.set_mode((width, height)) #this initializes the screen
pygame.display.set_caption("Fun Snake Game")
black, green = (0,0,0), (0,255,0) #colors for the game, black and green
clock = pygame.time.Clock() #this ithe nitializes the clock, it keeps track of the ,or the snake moves at a lightspeed
snake_x = 240 #x-coordinate of the snake's head (aligned with 20px grid)
snake_y = 240 #the y-coordinate of the snake's head (aligned with 20px grid)
snake_speed = 20 #the speed at which the snake moves
change_x = snake_speed
change_y = 0 #the speed in the x coordinate increases, but y stays 0 in the beginning
snake_body = [[snake_x, snake_y]]

def get_random_food_position(snake_body): #after the snake eats the food, the food is palced at another random place
    while True:
        x = random.randrange(0, 500, 20)
        y = random.randrange(0, 500, 20)
        if [x, y] not in snake_body:
            return x, y

#for food placement
food_x, food_y = get_random_food_position(snake_body)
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
                change_y = -snake_speed #y-negative
            elif event.key == pygame.K_DOWN: #down arrow
                change_x = 0
                change_y = snake_speed #y-positive

        if event.type == pygame.QUIT: #if the uses presses the 'x' button, the game ends
            pygame.quit()
            sys.exit()
    # Automatically move the snake based on current direction
    snake_x += change_x
    snake_y += change_y
    # 1. Add the brand new head position to the front of the list
    snake_body.insert(0, [snake_x, snake_y])

    screen.fill(black)
    #check if snake head hits the food (Eating logic)
    if snake_x == food_x and snake_y == food_y:
        food_x, food_y = get_random_food_position(snake_body)
    else:
        snake_body.pop() #removes the last element of the list (tail)
    
    pygame.draw.rect(screen, green, pygame.Rect(food_x, food_y, 20, 20)) #draws the food at apt places 
    for segment in snake_body:
        pygame.draw.rect(screen, green, pygame.Rect(segment[0], segment[1], 20, 20))
    pygame.display.flip() #this updates the screen to show what we've drawn
    clock.tick(5) #controls the speed of the game, 10 frames per second to keep it playable

