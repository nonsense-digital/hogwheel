import pygame
class knob_animation:
    def __init__(self, w, pos):
        self.w = w
        self.pos = pos
        self.frames = [pygame.image.load("assets/knob/knob0001.png").convert_alpha(), pygame.image.load("assets/knob/knob0002.png").convert_alpha(), pygame.image.load("assets/knob/knob0003.png").convert_alpha(), pygame.image.load("assets/knob/knob0004.png").convert_alpha(), pygame.image.load("assets/knob/knob0005.png").convert_alpha(), pygame.image.load("assets/knob/knob0006.png").convert_alpha(), pygame.image.load("assets/knob/knob0007.png").convert_alpha(), pygame.image.load("assets/knob/knob0008.png").convert_alpha()]
        self.spin = False
        self.current_frame = 0

    def draw(self):

        if not self.spin:
            self.w.blit(self.frames[0], self.pos)
        else:
            #everyting is animated at 15 fps (curently (subject to change)). this code plays one frame for every 4 rendred frames 
            self.w.blit(self.frames[int(self.current_frame/4)], self.pos)
            self.current_frame += 1
            if self.current_frame >= len(self.frames) * 4:
                self.current_frame = 0
                self.spin = False