import cv2
import numpy as np


class TilePlacement: 
    def __init__(self, sourceImage, horizontalField, verticalField):
      self.sourceImage = sourceImage
      self.horizontalField = horizontalField
      self.verticalField = verticalField
      self.tile = None
      self.tilesPlaced = []
      
      self.boundsRejected = 0 
      self.overlapRejected  =0 
      self.overlappingPixelRejected=0
      
      imageHeight, imageWidth = self.sourceImage.shape[:2]
      self.occupancyMask = np.zeros((imageHeight, imageWidth), dtype=np.uint8)
      
    
      
    def findPostion(self):
        return self.horizontalField, self.verticalField
    
      #calculate tile orotnation given GVFdirection atits center 
    def calculateOrientation(self, sourceImage, tile):
    
    #angleOfPlacedTiles = []
    
    #calculate centers of tiles 
         centerHorizontal = tile.x + tile.width//2
         centerVertical = tile.y +tile.height//2
    
    
    #see if centeris inside gvf 
         if (centerHorizontal < 0 or centerVertical < 0 or centerHorizontal >= self.horizontalField.shape[1]
             or centerVertical >= self.horizontalField.shape[0]): 
             raise ValueError("Center is outside of GVF")
    
    
    #gvf cector centered on tile
         gvfHorizontal = self.horizontalField[centerVertical, centerHorizontal]
         gvfVertical = self.verticalField[centerVertical, centerHorizontal]
         
         

     #formula is theta = arctangent(gy, gx)
         #angleOfTile = np.arctan2(gvfVertical, gvfHorizontal) 
         angleOfTile = np.arctan2(gvfVertical, gvfHorizontal) + np.pi/2
         
         
        # if len(self.tilesPlaced) < 10:
           # print("Tile center:", centerHorizontal, centerVertical)
           # print("GVF values:", gvfHorizontal, gvfVertical)
          #  print("Angle in degrees:", np.degrees(angleOfTile))
    
         tileOrientation = angleOfTile 
         tile.orientation = tileOrientation
    
    
         return tileOrientation


    def placeTile(self, tile):
        
        tileAngle = self.calculateOrientation(self.sourceImage, tile)
        tile.rotateTile(tileAngle)
    
        
        
        if not self.checkBounds(tile):
             self.boundsRejected +=1
             return False
    
    #check if tile overlaps 
        if self.calculateOverlap(self.sourceImage, tile): 
    #if not add
            self.overlapRejected +=1
        
            return False
        
        rows, columns = np.where(tile.mask > 0)
         
        imageX = tile.x + columns 
        imageY = tile.y + rows 
        self .occupancyMask[imageY, imageX] = 255 
        self.tilesPlaced.append(tile)
        return True 

    def calculateOverlap(self, sourceImage, tile):
        
       # overlappingPixels = 0
        
       # overlapMask = np.zeros(tile.mask.shape, dtype=bool)
        
        #totalTilePixels = np.count_nonzero(tile.mask)
        
        rows, columns = np.where(tile.mask > 0)
        
        if len(rows) == 0: 
           return True 
       
        imageX = tile.x + columns 
        imageY = tile.y + rows
        
        overlappingPixels = np.any (self.occupancyMask[imageY, imageX] > 0 )
        
        imageHeight, imageWidth = self.occupancyMask.shape
        valid=((imageX >= 0) & (imageX <imageWidth) &
               (imageY >= 0) &(imageY <imageHeight))
        
        #reject out of bounds pixesl
        if not np.all(valid):
            return True 
        
        overlappingPixels= np.any(self.occupancyMask[imageY, imageX] >0)
       
        if overlappingPixels: 
            self.overlappingPixelRejected+=1
        
        
        #if totalTilePixels ==0: 
           # return True
    
      #  for placedTile in self.tilesPlaced:
          #  overlapStartX = max(tile.x, placedTile.x)
           # overlapStartY = max(tile.y, placedTile.y)
                 
           # overlapEndX = min(tile.x + tile.width, 
                               #    placedTile.x + placedTile.width )
                 
          #  overlapEndY = min(tile.y + tile.height, 
                                  # placedTile.y + placedTile.height )
        #if this tile is equal in angle to that tile
     
     
            #if overlapStartX >= overlapEndX or overlapStartY >= overlapEndY:
                    # continue 
                 
           # tileMask = tile.mask[overlapStartY - tile.y:overlapEndY - tile.y, 
                                     # overlapStartX - tile.x:overlapEndX  - tile.x]
          #  placedMask = placedTile.mask[ overlapStartY - placedTile.y:overlapEndY - placedTile.y, 
                                      #overlapStartX - placedTile.x:overlapEndX  - placedTile.x]
           
           # overlappingArea = (tileMask > 0) & (placedMask> 0) 
            
           # tileStartX = overlapStartX - tile.x
           # tileStartY = overlapStartY - tile.y 
           # tileEndX = overlapEndX - tile.x 
           # tileEndY = overlapEndY - tile.y 
            
           # overlapMask[tileStartY:tileEndY, tileStartX: tileEndX] |= overlappingArea
            
        #overlappingPixels = np.count_nonzero(overlapMask & (tile.mask > 0))
                
      #  overlapPercentage = overlappingPixels /totalTilePixels
                
        return overlappingPixels 
        #check all sides/boudnaries of tile, left, right, top, bottom 
        
        
        #check if 2 squares are overlapping 
            #  if (tile.x < placedTile.x +  placedTile.width and tile.x + tile.width > placedTile.x and tile.y < placedTile.y + placedTile.height and tile.y + tile.height > placedTile.y):
                    
                # if np.any((tileMask > 0) & (placedMask > 0)):
                    # return True 
        
    # return False 
      
    
    def calculateCoverage(self):
        imageHeight, imageWidth = self.sourceImage.shape[:2]
        
        coverageMask = np.zeros((imageHeight, imageWidth), dtype= np.uint8)
        
        totalTilePixels = 0
        
        
        for tile in self.tilesPlaced: 
            rows, columns = np.where(tile.mask > 0 )
            
            totalTilePixels+= len(rows)
            imageX = tile.x + columns 
            imageY = tile.y + rows 
            
            valid = ((imageX >=0 ) & (imageX < imageWidth )
                     & (imageY >= 0 ) & (imageY < imageHeight))
                     
            coverageMask[imageY[valid], imageX[valid]] = 255
            
            
        coveredPixels = np.count_nonzero(coverageMask)
        totalPixels = imageHeight * imageWidth
            
        coveragePercentage = (coveredPixels/totalPixels) * 100
        
        print("Covered pixels:", coveredPixels)
        print("total image pixels, ", totalPixels)
       

            
        return coveragePercentage
        
        
        
        
         
    def checkBounds(self, tile): 
        
        rows, columns = np.where(tile.mask > 0 )
        
        if len(rows) == 0 or len(columns) == 0: 
            return False 
        
        imageHeight, imageWidth = self.sourceImage.shape[:2]
        
        left = tile.x + columns.min()
        right = tile.x + columns.max() + 1
        top = tile.y + rows.min()
        bottom = tile.y + rows.max() + 1
        
        #if (tile.x < 0 or tile.y  < 0 or tile.x + tile.width > imageWidth
           # or tile.y + tile.height > imageHeight): 
           
        if (left < 0 or top < 0 or right > imageWidth or bottom > imageHeight):
            return False 
        
        return True 