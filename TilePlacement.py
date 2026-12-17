import cv2
import numpy as np



# TilePlacement.py
# This class manages tile placement using GVF orientation, boundary checks,
# overlap detection, and image coverage calculations.
#
# Author:Sado Iman 
class TilePlacement: 
    # __init__ - Initializes tile placement data and the occupancy mask.
    # precondition: Source image and horizontal and vertical GVF fields are provided.
    # postcondition: Placement attributes and an empty occupancy mask are initialized.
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
      
    
    # findPostion - Returns the horizontal and vertical GVF fields.
    # precondition: GVF fields are initialized.
    # postcondition: Both GVF fields are returned. 
    def findPostion(self):
        return self.horizontalField, self.verticalField
    
      #calculate tile orotnation given GVFdirection atits center 
      
    # calculateOrientation - Calculates tile orientation using the GVF vector at its center.
    # precondition: Tile position and dimensions are initialized, and GVF fields are available.
    # postcondition: Tile orientation is calculated, stored, and returned.  
    def calculateOrientation(self, sourceImage, tile):
    
   
    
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
         
         

    
         angleOfTile = np.arctan2(gvfVertical, gvfHorizontal) + np.pi/2
         
         
       
    
         tileOrientation = angleOfTile 
         tile.orientation = tileOrientation
    
    
         return tileOrientation

    # placeTile - Rotates and attempts to place a tile without boundary violations or overlap.
    # precondition: Tile and GVF fields are initialized.
    # postcondition: Accepted tile is added to the placement list and occupancy mask; rejected placements return False.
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

    
    # calculateOverlap - Checks whether any occupied tile pixels overlap the new tile.
    # precondition: Tile mask and occupancy mask are initialized, and tile is within bounds.
    # postcondition: Returns True if overlapping pixels are found; otherwise returns False.
    def calculateOverlap(self, sourceImage, tile):
      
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
        
                
        return overlappingPixels 
       
    
    # calculateCoverage - Calculates the percentage of unique image pixels covered by placed tiles.
    # precondition: Source image dimensions and placed tile masks are available.
    # postcondition: Coverage percentage is calculated, printed, and returned.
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
        
        
        print("Covered Pixels:", coveredPixels)
        print("Total Image Pixels: ", totalPixels)
         
        return coveragePercentage
        
    # checkBounds - Checks whether all occupied tile pixels are inside the image.
    # precondition: Tile mask and source image dimensions are available.
    # postcondition: Returns True if the tile is within image boundaries; otherwise returns False.   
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