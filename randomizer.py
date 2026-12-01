from __future__ import annotations
from item import Item
import random, json, item, sys, math

# Class that handles the custom weighted randomization and pity system for the wheel
class Randomizer:
    # base constructor, inits rolls to zero and 2 lists of items to pick from
    def __init__(self, low_tier:list[Item]=None, high_tier:list[Item]=None):
        self._low_tier = low_tier
        self._high_tier = high_tier
        self._rolls = 0

    # gets the 2 lists from a json file
    @classmethod
    def from_file(cls, filename:str) -> Randomizer:
        low_tier = []
        high_tier = []

        # open json file
        try:
            with open(filename, "r", encoding="utf-8") as file:
                data = json.load(file)

            # unpack to the lists
            low_tier = [Item(**item) for item in data["low_tier"]]
            high_tier = [Item(**item) for item in data["high_tier"]]
        except OSError as e:
            raise FileNotFoundError(f"Could not open item list file \'{filename}\'")
        
        return cls(low_tier, high_tier)
    
    # gets a random item from the lists, given the randomizer weight and pity system formula
    def roll(self) -> Item:
        self._rolls += 1 # increment the roll (1-10)
        chance = 0.23 * math.log(self._rolls) + 0.1 # get odds for a high-tier item
        items = self._high_tier if random.random() <= chance else self._low_tier # randomly determine high or low tier
        return self.weighted_pick(items)
    
    # picks a random item from a weighted list of items
    @staticmethod
    def weighted_pick(items:list[Item]) -> Item:
        chance_level = 1.0
        choice = random.random()
        for item in items:
            chance_level -= item.chance
            if chance_level <= choice:
                return item
        return items[-1] # hopefully this doesn't happen
    
    # reset rolls
    def reset(self):
        self._rolls = 0
    
    # GETTER AND SETTER SLOP
    @property
    def rolls(self):
        return self._rolls



