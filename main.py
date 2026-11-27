import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS, LINE_WIDTH
from logger import log_state, log_event
from circleshape import CircleShape
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys
from shot import Shot


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


    # Initialize pygame and create the game window
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # delta time
    clock = pygame.time.Clock()
    dt = 0.0


    # Create sprite groups for updatable and drawable objects
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    # instantiate player
    Player.containers = (updatable, drawable)  # Set the container for the Player class
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # instantiate asteroids
    Asteroid.containers = (updatable, drawable, asteroids)  # Set the container for the Asteroid class
    AsteroidField.containers = (updatable,)  # Set the container for the AsteroidField class
    AsteroidField()  # Create an instance of AsteroidField to start spawning asteroids

    # instantiate shots
    Shot.containers = (updatable, drawable, shots)

    # Game Loop
    running = True
    while running:
        dt = clock.tick(60) / 1000  # Delta time in seconds
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.fill("black")
        

        updatable.update(dt)
        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()

        # Check for collisions between the player and asteroids
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                running = False  # End the game loop on collision
                sys.exit()  # Exit the program

        for shot in shots:
            for asteroid in asteroids:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()  # Remove the shot from all groups
                    break 


if __name__ == "__main__":
    main()
