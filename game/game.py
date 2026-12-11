import pygame
from game.animations import *

def game_main(): 
    pygame.init()
    w = pygame.display.set_mode((1080, 1920), pygame.SCALED | pygame.RESIZABLE | pygame.FULLSCREEN)
    c = pygame.time.Clock()
    knob = knob_animation(w, (0, 0))
    ball = ball_animation(w, (0, 0))
    gacha = pygame.image.load("assets/gacha/base.png").convert_alpha()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            #start the animation for spinning the knob
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not knob.move and not ball.move:
                    roll(w, knob)
                elif event.key == pygame.K_SPACE and ball.move: #currently, space is used to exit the sequence. later on, there will be 2 keys, one to continue playing, and another to restart
                    #ball.move should probably be replaced with whatever variable is set to true while the animation forthe result is runnisg, but since that is currently not implemented, ball.move is used
                    ball.move = False
                    ball.current_frame = 0

                elif event.key == pygame.K_ESCAPE: #this should probably be removed from the final project, but I was getting annoyed closing the game by clicking on my 2nd monitor and then closing it through my xfce pannel
                    running = False

        #drawing
        w.fill((240, 255, 250))  # Clear the screen
        w.blit(gacha, (0, 0)) #gacha machine
        knob.draw(ball) #ball is passed through here just so its aninimation can start when the knob finishes. This may be suboptimal
        ball.draw()
        
        
        c.tick(60)
        pygame.display.flip()  # Update the display
    
    pygame.quit()

