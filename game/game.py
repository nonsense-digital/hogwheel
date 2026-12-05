import pygame
from game.animations import *

def game_main(): 
    pygame.init()
    w = pygame.display.set_mode((1080, 1920), pygame.SCALED | pygame.RESIZABLE | pygame.FULLSCREEN)
    c = pygame.time.Clock()
    knob = knob_animation(w, (0, 0))

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            #start the animation for spinning the knob
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not knob.spin:
                    knob.spin = True

        #drawing
        w.fill((240, 255, 250))  # Clear the screen
        pygame.draw.rect(w, (166, 32, 53), (252, 370, 576, 1320)) #gacha machine
        knob.draw()
        
        
        c.tick(60)
        pygame.display.flip()  # Update the display
    
    pygame.quit()

