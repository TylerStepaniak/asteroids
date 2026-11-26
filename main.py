import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS, LINE_WIDTH
from logger import log_state
from circleshape import CircleShape
from player import Player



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

    
    # instantiate player
    Player.containers = (updatable, drawable)  # Set the container for the Player class
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)



    # Game Loop
    running = True
    while running:
        dt = clock.tick(60) / 1000  # Delta time in seconds
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        

        updatable.update(dt)
        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()







if __name__ == "__main__":
    main()
