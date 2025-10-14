import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, ASTEROID_KINDS, ASTEROID_MAX_RADIUS, ASTEROID_MIN_RADIUS, ASTEROID_SPAWN_RATE
from player import Player

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # create groups
    updatables = pygame.sprite.Group()
    drawables = pygame.sprite.Group()

    # instruction to add players to these container groups
    Player.containers = (updatables, drawables)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
         # Check for window closing and quit program if so
         for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
         screen.fill("black")
         updatables.update(dt)
         for drawable in drawables:
             drawable.draw(screen)
         pygame.display.flip()

         # Restrict framerate to 60FPS tp use less of CPU
         dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
