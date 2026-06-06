import pygame
import random

pygame.init()

# Screen
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Sprites Without Groups")

# Colors
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)

# Sprite class
class MySprite:
    def __init__(self, color, x, y):
        self.image = pygame.Surface((50, 50))
        self.image.fill(color)
        self.rect = self.image.get_rect(center=(x, y))

    def change_color(self):
        self.image.fill((
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        ))

# Create sprites
sprite1 = MySprite(RED, 200, 300)
sprite2 = MySprite(BLUE, 400, 300)
sprite3 = MySprite(GREEN, 600, 300)

# Game loop
running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                sprite1.change_color()
                sprite2.change_color()
                sprite3.change_color()

    # Draw
    screen.fill(WHITE)
    screen.blit(sprite1.image, sprite1.rect)
    screen.blit(sprite2.image, sprite2.rect)
    screen.blit(sprite3.image, sprite3.rect)

    pygame.display.update()
    clock.tick(60)

pygame.quit()














































