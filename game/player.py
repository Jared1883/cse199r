import pygame

class Player:
    def __init__(self, x, y, size, speed):
        self.rect = pygame.Rect(x, y, size, size)
        self.speed = speed

        self.image = pygame.image.load(
            "assets/sprites/player/idle_0.png"
        ).convert_alpha()
        self.image = pygame.transform.scale(self.image, (64, 64))

        self.idle_frames = []
        for i in range(2):
            img = pygame.image.load(
                f"assets/sprites/player/idle_{i}.png"
            ).convert_alpha()
            img = pygame.transform.scale(img, (size, size))
            self.idle_frames.append(img)
        
        self.current_frame = 0
        self.image = self.idle_frames[self.current_frame]

        self.animation_timer = 0
        self.animation_speed = 400

    def update(self, keys, screen_width, screen_height, dt):
        if keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_d]:
            self.rect.x += self.speed
        if keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_s]:
            self.rect.y += self.speed

        self.rect.x = max(0, min(self.rect.x, screen_width - self.rect.width))
        self.rect.y = max(0, min(self.rect.y, screen_height - self.rect.height))

        self.animation_timer += dt

        if self.animation_timer >= self.animation_speed:
            self.animation_timer = 0
            self.current_frame = (self.current_frame + 1) % len(self.idle_frames)
            self.image = self.idle_frames[self.current_frame]

    def draw(self, screen):
        screen.blit(self.image, self.rect)
