import cv2 
import os 

from TileContainer import TileContainer 
from Tile import Tile 

tile = Tile(None, 50, 50, 100, 100)

Tile.loadTile(tile, "Assets/Images/lena.jpg")

print(tile.getTile)