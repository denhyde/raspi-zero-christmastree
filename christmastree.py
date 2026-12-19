# Random twinkling lights for The Pi Hut 3D RGB Xmas Tree
# Needs The Pi Hut's tree.py in the SAME folder as this file.

from tree import RGBXmasTree
import colorsys
import random
from time import sleep

# ---- Settings you can change -------------------------------------------
BRIGHTNESS = 0.05    # 0.0 (off) to 1.0 (full). 0.05-0.2 is plenty indoors.
DELAY = 0.3          # seconds between changes
CHANGES_PER_STEP = 3 # how many LEDs change colour each step
STAR_COLOUR = None   # e.g. (1, 0.8, 0) for a steady gold star, or None for random
# ------------------------------------------------------------------------

STAR = 3  # the star at the top is pixel 3

tree = RGBXmasTree(brightness=BRIGHTNESS)


def random_colour():
    # Random hue at full saturation, so colours are bright and vivid
    # rather than washed-out pastels.
    r, g, b = colorsys.hsv_to_rgb(random.random(), 1, 1)
    return (r, g, b)


try:
    # Start with every LED a random colour
    colours = [random_colour() for _ in range(len(tree))]
    if STAR_COLOUR is not None:
        colours[STAR] = STAR_COLOUR
    tree.value = colours

    while True:
        for _ in range(CHANGES_PER_STEP):
            i = random.randrange(len(tree))
            if i == STAR and STAR_COLOUR is not None:
                continue
            colours[i] = random_colour()
        tree.value = colours  # update all 25 LEDs in one go
        sleep(DELAY)

except KeyboardInterrupt:
    pass
finally:
    tree.off()
    tree.close()
