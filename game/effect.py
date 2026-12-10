from __future__ import annotations
from pygame import Surface
from enum import StrEnum, auto
import json
import pygame

# effect animation types
class Animation(StrEnum):
    NONE = auto()
    SPIN = auto()
    SHAKE = auto()
    OSCILLATE = auto()
    GROW = auto()

# an effect that triggers when a roll is completed
class Effect:
    def __init__(self, name:str, image:Surface|str, fall_speed:float=1.0, animation:Animation=Animation.NONE, animation_speed:float=1.0):
        self._name = name
        self._image = image if isinstance(image, Surface) else pygame.image.load(image)
        self._fall_speed = fall_speed
        self._animation = animation
        self._animation_speed = animation_speed

    @property
    def name(self):
        return self._name

    @property
    def image(self):
        return self._image

    @property
    def fall_speed(self):
        return self._fall_speed

    @property
    def animation(self):
        return self._animation

    @property
    def animation_speed(self):
        return self._animation_speed

# init effects dict from file
fx = {}
def load_from_file(filename:str):
    with open(filename, "r", encoding="utf8") as file:
        data = json.load(file)
        fx.update({name: Effect(name, **effect) for name, effect in data.items()})
