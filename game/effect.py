from __future__ import annotations
from pygame import Surface
from enum import StrEnum, auto
import json

# effect animation types
class Animation(StrEnum):
    NONE = auto()
    SPIN = auto()
    SHAKE = auto()
    OSCILLATE = auto()
    GROW = auto()

# an effect that triggers when a roll is completed
class Effect:
    def __init__(self, image:Surface, fall_speed:float=1.0, animation:Animation=NONE, animation_speed:float=1.0):
        self._image = image
        self._fall_speed = fall_speed
        self._animation = animation
        self._animation_speed = animation_speed

# init effects dict from file
fx = {}
def load_from_file(filename:str):
    with open(filename, "r", encoding="utf8") as file:
        data = json.load(file)
        fx.update({effect["name"]: Effect(**effect) for effect in data})
