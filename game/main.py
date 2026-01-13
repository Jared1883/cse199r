import pygame
import sys
from player import Player
from game_state import GameState
from ui.menu import draw_menu

pygame.init()

WIDTH, HEIGHT = 300, 200

PLAYER_SIZE = 64
PLAYER_SPEED = 2

state = GameState.MENU
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Desktop Dungeon")

clock = pygame.time.Clock()
running = True

player = Player(
    WIDTH // 2 - PLAYER_SIZE // 2,
    HEIGHT // 2 - PLAYER_SIZE // 2,
    PLAYER_SIZE,
    PLAYER_SPEED
)

while running:
    dt = clock.tick(60)
    keys = pygame.key.get_pressed()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill((30, 30, 30))
    
    if state == GameState.MENU:
        draw_menu(screen, WIDTH, HEIGHT)
        if keys[pygame.K_RETURN]:
            state = GameState.FOCUS
    elif state == GameState.FOCUS:
        player.update(keys, WIDTH, HEIGHT, dt)
        player.draw(screen)
        #TODO: timer updates, dungeon logic
    elif state == GameState.RESULTS:
        draw_results(screen)

    pygame.display.flip()

pygame.quit()
sys.exit()