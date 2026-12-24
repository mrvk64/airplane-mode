# Cameras for the tall pictures: name -> (location, look at, lens[, f-stop, focus]) or a factor for the wide picture's lens.
from amlib import *
TALL = {
    'beach': ((1.7, -3.6, 1.2), (.95, 9, 2.0), 34),
    'clones': ((.0, -6.0, .75), (0, 3, .12), 34, 5.6, (0, .3, 0)),
    'coffee': .74,
    'gravball': .95,
    'desert': .95,
    'snowglobe': ((.2, -6.9, .75), (.02, 0, .10), 41, 3.2, (0, -1.2, 0)),
}


def dress(name):
    """Changes to a scene that only the tall picture needs."""
