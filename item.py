import pygame
from game.effect import Effect, fx
from pygame import Surface

class Item:
    # create the class
    def __init__(self, name:str, chance:float, image:Surface|str, effect:Effect|str):
        self._name = name
        self._chance = chance
        self._image = image if isinstance(image, Surface) else pygame.image.load(image)
        self._effect = effect if isinstance(effect, Effect) else fx[effect]
    
    # GETTER AND SETTER SLOP
    @property
    def name(self):
        return self._name
    
    @property
    def chance(self):
        return self._chance

    @property
    def image(self):
        return self._image
    
    @property
    def effect(self):
        return self._effect