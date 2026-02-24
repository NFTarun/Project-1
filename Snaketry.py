import pygame # type: ignore
import random

pygame.init()

#Borderss
WIDTH = 600
HEIGHT = 400
BLOCK = 20
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLACK = (0, 0, 0)


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
#timer
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 25)

def draw_snake(snake_list):
    for block in snake_list:
        pygame.draw.rect(screen, GREEN, [block[0], block[1], BLOCK, BLOCK])
#Logicx
def game():
    game_over = False
    game_close = False

    x = WIDTH // 2
    y = HEIGHT // 2

    x_c = 0
    y_c = 0

    snake_list = []
    snake_length = 1

    fruit_x = random.randrange(0, WIDTH - BLOCK, BLOCK)
    fruit_y = random.randrange(0, HEIGHT - BLOCK, BLOCK)
# More Logicx
    while not game_over:

        while game_close:
            screen.fill(BLACK)
            msg = font.render("Game Over! Press Q to Quit or C to Play Again", True, RED)
            screen.blit(msg, [50, HEIGHT // 2])
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game()
            #KeyInputs
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x_c = -BLOCK
                    y_c = 0
                elif event.key == pygame.K_RIGHT:
                    x_c = BLOCK
                    y_c = 0
                elif event.key == pygame.K_UP:
                    y_c = -BLOCK
                    x_c = 0
                elif event.key == pygame.K_DOWN:
                    y_c = BLOCK
                    x_c = 0
#
        x += x_c
        y += y_c

        
        if x >= WIDTH or x < 0 or y >= HEIGHT or y < 0:
            game_close = True

        screen.fill(BLACK)
        pygame.draw.rect(screen, RED, [fruit_x, fruit_y, BLOCK, BLOCK])

        snake_head = []
        snake_head.append(x)
        snake_head.append(y)
        snake_list.append(snake_head)

    #Wall Deaths
        if len(snake_list) > snake_length:
            del snake_list[0]

        
        for block in snake_list[:-1]:
            if block == snake_head:
                game_close = True

        draw_snake(snake_list)

        pygame.display.update()

        #Eating 
        if x == fruit_x and y == fruit_y:
            fruit_x = random.randrange(0, WIDTH - BLOCK, BLOCK)
            fruit_y = random.randrange(0, HEIGHT - BLOCK, BLOCK)
            snake_length += 1

        clock.tick(7)

    pygame.quit()

game()