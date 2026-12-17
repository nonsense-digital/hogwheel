import pygame
from randomizer import Randomizer
from game.effect import load_from_file

load_from_file("data/fx.json")
randy = Randomizer().from_file("data/items.json") #this is just a placeholder for testing the animation. the randomizer will be used to determine what item is displayed at the end of the animation

#function that initiates the spin sequence
def roll(w, knob):

    knob.move = True #at the end of the knob's animation, it starts the ball animation, which ends by displaying the result of the roll

"""
Objects for each animnated component
"""
class knob_animation:
    def __init__(self, w, pos):
        self.w = w
        self.pos = pos
        self.frames = [pygame.image.load("assets/knob/knob0001.png").convert_alpha(), pygame.image.load("assets/knob/knob0002.png").convert_alpha(), pygame.image.load("assets/knob/knob0003.png").convert_alpha(), pygame.image.load("assets/knob/knob0004.png").convert_alpha(), pygame.image.load("assets/knob/knob0005.png").convert_alpha(), pygame.image.load("assets/knob/knob0006.png").convert_alpha(), pygame.image.load("assets/knob/knob0007.png").convert_alpha(), pygame.image.load("assets/knob/knob0008.png").convert_alpha()]
        self.move = False
        self.current_frame = 0

    def draw(self, ball):

        if not self.move:
            self.w.blit(self.frames[0], self.pos)
        else:
            #everyting is animated at 15 fps (curently (subject to change)). this code plays one frame for every 4 rendred frames 
            self.w.blit(self.frames[int(self.current_frame/4)], self.pos)
            self.current_frame += 1
            if self.current_frame >= len(self.frames) * 4:
                self.current_frame = 0
                self.move = False
                ball.move = True #this starts the ball animation when the knob animation is finished

class ball_animation:
    def __init__(self, w, pos):
        self.w = w
        self.pos = pos
        self.frames = [pygame.image.load("assets/ball/0001.png").convert_alpha(), pygame.image.load("assets/ball/0002.png").convert_alpha(), pygame.image.load("assets/ball/0003.png").convert_alpha(),
                        pygame.image.load("assets/ball/0004.png").convert_alpha(), pygame.image.load("assets/ball/0005.png").convert_alpha(), pygame.image.load("assets/ball/0006.png").convert_alpha(),
                          pygame.image.load("assets/ball/0007.png").convert_alpha(), pygame.image.load("assets/ball/0008.png").convert_alpha(), pygame.image.load("assets/ball/0009.png").convert_alpha(),
                            pygame.image.load("assets/ball/0010.png").convert_alpha(), pygame.image.load("assets/ball/0011.png").convert_alpha(), pygame.image.load("assets/ball/0012.png").convert_alpha(),
                              pygame.image.load("assets/ball/0013.png").convert_alpha(), pygame.image.load("assets/ball/0014.png").convert_alpha(), pygame.image.load("assets/ball/0015.png").convert_alpha(),
                                pygame.image.load("assets/ball/0016.png").convert_alpha(), pygame.image.load("assets/ball/0017.png").convert_alpha(), pygame.image.load("assets/ball/0018.png").convert_alpha(),
                                  pygame.image.load("assets/ball/0019.png").convert_alpha(), pygame.image.load("assets/ball/0020.png").convert_alpha(), pygame.image.load("assets/ball/0021.png").convert_alpha()]
        self.move = False
        self.current_frame = 0

    def draw(self):

        if self.move:
            #everyting is animated at 15 fps (curently (subject to change)). this code plays one frame for every 4 rendred frames 
            if not(self.current_frame >= len(self.frames) * 4):
                self.w.blit(self.frames[int(self.current_frame/4)], self.pos)
                self.current_frame += 1
            elif self.current_frame == len(self.frames) * 4:
                self.current_frame += 1
                self.w.blit(self.frames[len(self.frames) - 1], self.pos)
                return randy.roll()
            else:
                self.w.blit(self.frames[len(self.frames) - 1], self.pos) #once th animation finished, it sits on the last frame until input is recieved

    def stop(self, again):
        self.current_frame = 0
        self.move = False
        if again and randy.rolls <= 10:
            print("again " + str(randy.rolls))
        else: 
            randy.reset()
            print("poop")

def draw_fx(w, fx, font):
    text = font.render(fx.name, True, (90, 60, 10))
    text_rect = text.get_rect(center=(w.get_width()/2, w.get_height()/2))
    img_rect = fx.image.get_rect(center=(w.get_width()/2, w.get_height()/2))
    w.blit(fx.image, img_rect)
    w.blit(text, text_rect)
    


