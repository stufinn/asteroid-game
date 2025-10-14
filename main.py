import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, ASTEROID_KINDS, ASTEROID_MAX_RADIUS, ASTEROID_MIN_RADIUS, ASTEROID_SPAWN_RATE

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    while True:
         # Check for window closing and quit program if so
         for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
         screen.fill("black")
         pygame.display.flip()
         
         # Restrict framerate to 60FPS tp use less of CPU
         dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
