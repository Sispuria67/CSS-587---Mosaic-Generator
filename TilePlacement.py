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
    
      #calculate tile orotnation given GVFdirection at its center 
def calculateOrientation(self, sourceImage, tile):
    
    angleOfPlacedTiles = []
    
    #calculate centers of tiles 
    centerHorizontal = (tile.x + tile.width)/2 
    centerVertical = (tile.y +tile.height)/2
    
    
    
    #gvf cector centered on tile
    gvfHorizontal = self.horizontalField[centerHorizontal, centerVertical]
    gvfVertical = self.verticalField[centerVertical, centerHorizontal]
    
     #formula is theta = arctangent(gy, gx)
    angleOfTile = np.arctan2(gvfVertical, gvfHorizontal)
    
    tileOrientation = angleOfTile
    
    
    return angleOfTile


def placeTile(self, tile):
    
    #check if tile overlaps 
    if not self.calculateOverlap(self.sourceImage, tile): 
        self.calculateOrientation(self.sourceImage, tile)
    
    #if not add
    self.tilesPlaced.append(tile)
    


def calculateOverlap(self, sourceImage, tile):
    
    for tile in self.tilePlaced:
        #if this tile is equal in angle to that tile
        
        #check all sides/boudnaries of tile, left, right, top, bottom 
        rightTile = tile.x
        leftTile =  tile.y
        bottomTile = tile.height
        topTile = tile.width 
        
        
        placedRight = tile.x
        placedLeft = tile.y 
        placedBottom = tile.height 
        placedHeight = tile.width 
        
        
        #check if 2 squares are overlapping 
        if (rightTile < placedRight and leftTile > placedLeft and leftTile > placedBottom):
            return true 
        
    return false 