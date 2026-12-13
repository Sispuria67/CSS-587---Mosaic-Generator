import cv2
import numpy as np


class TilePlacement: 
    def __init__(self, sourceImage, horizontalField, verticalField):
      self.sourceImage = sourceImage
      self.horizontalField = horizontalField
      self.verticalField = verticalField
      self.tile = None
      self.tilesPlaced = []
      
      
      
      
    def findPostion(self):
        return self.horizontalField, self.verticalField
    
      #calculate tile orotnation given GVFdirection atits center 
    def calculateOrientation(self, sourceImage, tile):
    
    #angleOfPlacedTiles = []
    
    #calculate centers of tiles 
         centerHorizontal = tile.x + tile.width//2
         centerVertical = tile.y +tile.height//2
    
    
    #see if centeris inside gvf 
         if (centerHorizontal >= self.horizontalField.shape[1]
             or centerVertical >= self.horizontalField.shape[0]): 
             raise ValueError("Center is outside of GVF")
    
    
    #gvf cector centered on tile
         gvfHorizontal = self.horizontalField[centerVertical, centerHorizontal]
         gvfVertical = self.verticalField[centerVertical, centerHorizontal]
    
     #formula is theta = arctangent(gy, gx)
         angleOfTile = np.arctan2(gvfVertical, gvfHorizontal)
    
         tileOrientation = angleOfTile
         tile.orientation = tileOrientation
    
    
         return angleOfTile


    def placeTile(self, tile):
    
    #check if tile overlaps 
     if not self.calculateOverlap(self.sourceImage, tile): 

         
         tileAngle = self.calculateOrientation(self.sourceImage ,tile)
         
         tile.rotateTile(tileAngle)
    
    #if not add
         self.tilesPlaced.append(tile)
         return True 
    
     return False 

    def calculateOverlap(self, sourceImage, tile):
    
          for placedTile in self.tilesPlaced:
        #if this tile is equal in angle to that tile
        
        
        #check all sides/boudnaries of tile, left, right, top, bottom 
        
        
        #check if 2 squares are overlapping 
              if (tile.x < placedTile.x +  placedTile.width and tile.x + tile.width > placedTile.x and tile.y < placedTile.y + placedTile.height and tile.y + tile.height > placedTile.y):
                     return True 
        
          return False 