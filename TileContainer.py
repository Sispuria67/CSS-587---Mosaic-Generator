import cv2


class TileContainer: 
      
      def __init__(self, tile):
        self.tile = []
        self.tileOrientation 
        self.tilePosition
        
      
      def addTiles(self, tiles): 
            self.tile.append(tiles)

      def getTile(self): 
       return self.tiles


      def getTileCount(self): 
       return len(self.tiles)
      