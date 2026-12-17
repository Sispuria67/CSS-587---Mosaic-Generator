import cv2
import numpy as np

# TileContainer.py
# This class stores and manages the collection of tiles used to generate
# the artificial mosaic.
#
# Author: Sado Iman 
class TileContainer: 
      
      # __init__ - Initializes an empty tile collection.
      # precondition: None.
      # postcondition: An empty list for storing tiles is created.
      def __init__(self):
        self.tiles = []

      # addTiles - Adds a tile to the container.
      # precondition: A tile object is provided.
      # postcondition: The tile is appended to the collection.
      def addTiles(self, tiles): 
            self.tiles.append(tiles)

      # getTile - Returns a tile at the specified index.
      # precondition: The index is within the collection's valid range.
      # postcondition: The tile at the specified index is returned.
      def getTile(self, index): 
       return self.tiles[index]

      # getTileCount - Returns the number of tiles in the container.
      # precondition: The tile collection is initialized.
      # postcondition: The number of stored tiles is returned.
      def getTileCount(self): 
       return len(self.tiles)
      