import cv2
import numpy as np


class TileContainer: 
      
      def __init__(self):
        self.tiles = []
       # self.tileOrientation 
       
    
      #  self.tilePosition
        
      
      def addTiles(self, tiles): 
            self.tiles.append(tiles)

      def getTile(self, index): 
       return self.tiles[index]


      def getTileCount(self): 
       return len(self.tiles)
      