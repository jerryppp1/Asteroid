import pygame
from constants import *
from player import Player



def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    Game_State = True
    clock = pygame.time.Clock() 
    dt = 0 
    play = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2) # initialize the original player
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    while Game_State == True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
             Game_State = False
       
        screen.fill("black")
        play.draw(screen)
        play.update(dt)
        pygame.display.flip()
        dt = clock.tick(60)/1000




if __name__ == "__main__":
    main()
