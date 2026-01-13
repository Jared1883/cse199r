import pygame

def draw_menu(screen, width, height):
    screen.fill((30, 30, 30))
    font = pygame.font.SysFont(None, 30)
    title = font.render("Desktop Dungeon", True, (255, 94, 91))
    subtitle = font.render("Press ENTER to Start", True, (150, 94, 91))

    screen.blit(title, (width//2 - title.get_width()//2, height//2 - 60))
    screen.blit(subtitle, (width//2 - subtitle.get_width()//2, height//2))