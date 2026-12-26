bl_info = {"name": "GigaByte Kit", "author": "Sajawal Gigabyte", "version": (1, 0, 0), "blender": (4, 2, 0),
           "location": "Python: import gigabyte_kit as gb", "description": "Claude film kit: blocky characters, worlds, cameras, finishing", "category": "Animation"}
from . import util, mats, faces, look, cast, director, town, story, post, render
try:  # premium module (GigaByte AI Lab); the free kit works without it
    from . import cinema
except ImportError:
    cinema = None
def register(): pass
def unregister(): pass
