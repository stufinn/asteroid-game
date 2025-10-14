import sys
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, ASTEROID_KINDS, ASTEROID_MAX_RADIUS, ASTEROID_MIN_RADIUS, ASTEROID_SPAWN_RATE
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    # create groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Shot.containers = (shots, updatable, drawable)

    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    asteroid_field = AsteroidField()
    
    # instruction to add players to these container groups
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    
    dt = 0

    while True:
         # Check for window closing and quit program if so
         for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
         screen.fill("black")
         updatable.update(dt)
         for asteroid in asteroids:
             if player.collision_check(asteroid):
                 sys.exit("Game Over!")
         for item in drawable:
             item.draw(screen)

         pygame.display.flip()

         # Restrict framerate to 60FPS tp use less of CPU
         dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
