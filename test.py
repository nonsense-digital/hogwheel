from game import effect
from randomizer import Randomizer
import json

effect.load_from_file("data/fx.json")

r = Randomizer.from_file("data/items.json")
print(r._low_tier[0].__dict__)