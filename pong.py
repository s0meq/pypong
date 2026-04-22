import pygame
import random

# Setup
pygame.init()
window_width = 1280
window_height = 720
window = pygame.display.set_mode((window_width, window_height))
clock = pygame.time.Clock()
running = True

player_one_pos = [30, 30]                                   # X, Y
player_two_pos = [window_width - 50, window_height - 130]   # X, Y
#ball_pos = [window_width/2, window_height/2]                # X, Y

move_speed = 5

#ball_speed = 1.6

ball_direction = pygame.math.Vector2(0, 0)

game_active = False

player_one_points = 0
player_two_points = 0

# Main loop
while running:
    # Poll for events
    # pygame.QUIT means user clicked X to close the window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                game_active = True
                ball_direction = pygame.math.Vector2(random.randrange(80, 100)/100.0, random.randrange(-100, 100)/100)
                #print(ball_direction)

    if not(game_active):
        ball_pos = [window_width/2, window_height/2]
        ball_speed = 3

    player_one = pygame.Rect(player_one_pos[0], player_one_pos[1], 20, 100)
    player_two = pygame.Rect(player_two_pos[0], player_two_pos[1], 20, 100)
    ball = pygame.Rect(ball_pos[0], ball_pos[1], 30, 30)
    
    keys = pygame.key.get_pressed()

    # Player 1 movement
    if keys[pygame.K_w] and player_one_pos[1] > 30: player_one_pos[1] -= move_speed # Move up
    if keys[pygame.K_s] and player_one_pos[1] < window_height - 130: player_one_pos[1] += move_speed # Move down

    # Player 2 movement
    if keys[pygame.K_UP] and player_two_pos[1] > 30: player_two_pos[1] -= move_speed
    if keys[pygame.K_DOWN] and player_two_pos[1] < window_height - 130: player_two_pos[1] += move_speed

    # Collision check
    if ball.bottom >= window_height: 
        ball_direction.y *= -1
        ball_speed += 0.2
        ball.bottom = window_height
    if ball.top <= 0: 
        ball_direction.y *= -1
        ball_speed += 0.2
        ball.top = 0

    if ball.left <= 0:
        game_active = False
        player_two_points += 1
    
    if ball.right >= window_width: 
        game_active = False
        player_one_points += 1

    if ball.colliderect(player_one):
        ball_direction.y = random.randrange(-70, 70)/100
        ball_direction.x *= -1
        ball.left = player_one.right + 2
        ball_pos[0] = ball.x
    if ball.colliderect(player_two):
        ball_direction.y = random.randrange(-70, 70)/100
        ball_direction.x *= -1
        ball.right = player_two.left - 2
        ball_pos[1] = ball.y

    # Ball movement
    if ball_direction.length() > 0:
        ball_direction = ball_direction.normalize()
    
    ball_velocity = ball_direction * ball_speed
    ball_pos[0] += ball_velocity.x
    ball_pos[1] += ball_velocity.y

    # Render game to window
    window.fill("Black") # Reset window atthe start of the render

    pygame.draw.rect(window, "white", player_one)
    pygame.draw.rect(window, "white", player_two)
    pygame.draw.ellipse(window, "white", ball)

    pygame.display.flip() # Make render visible on window
 
    clock.tick(144) # Limit FPS to 144

pygame.quit()