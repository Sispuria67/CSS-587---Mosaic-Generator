import cv2
import numpy as np

# MosaicRender.py
# This class renders accepted tiles onto an output canvas to generate
# the final artificial mosaic image.
#
# Author: Sado Iamn 
class MosaicRender: 
    
    # __init__ - Initializes the source image and rendering properties.
    # precondition: A valid source image is provided.
    # postcondition: Source image, output image, and gap are initialized.
    def __init__(self, sourceImage):
        self.sourceImage = sourceImage
        self.outputImage = None
        self.gap = 0
       

    # initalizeCanvas - Creates and initializes the output canvas.
    # precondition: Source image is initialized.
    # postcondition: Output canvas is created and returned.
    def initalizeCanvas(self):
       # self.outputImage = self.sourceImage.copy()
        self.outputImage = np.full_like(self.sourceImage, 200)
        return self.outputImage


    # renderTile - Draws an individual tile onto the output canvas using its mask.
    # precondition: Output canvas and tile image, position, and masks are initialized.
    # postcondition: Tile pixels are blended onto the corresponding canvas region.
    def renderTile(self, tile):
     
     #get tile as image 
     
     tileImage = tile.getTile()
     
     #get dimensions of tile: height and width 
     
     tileHeight = tileImage.shape[0]
     tileWidth = tileImage.shape[1]
     
     tileX = tile.x
     tileY = tile.y
     
     #place tile on output image 
     
     endY = tileY + tileHeight
     endX = tileX + tileWidth
     
     startX = max(0, tileX)
     startY = max(0, tileY)
     endX = min(self.outputImage.shape[1], endX)
     endY = min(self.outputImage.shape[0], endY)
     
     
     
     if startX >= endX or startY >= endY:
        return 
    
    
     tileMask = tile.mask 
   
     tileStartX = startX - tileX
     tileStartY = startY - tileY
     tileEndX = tileStartX + (endX - startX)
     tileEndY = tileStartY + (endY -startY)
     
             
     tileRegion = tileImage[tileStartY:tileEndY, tileStartX:tileEndX]
     
     tileMask = tile.mask.copy()
     
     maskRegion = tileMask[tileStartY:tileEndY, tileStartX:tileEndX]
     
     outputRegion = self.outputImage[startY: endY, startX: endX]
     

     renderMaskRegion = tile.renderMask[tileStartY: tileEndY, tileStartX:tileEndX]
     
     alpha = renderMaskRegion.astype(np.float32)/255.0   

     
     blended= (tileRegion.astype(np.float32) * alpha[:, :, None] + outputRegion.astype(np.float32) *
               (1.0 -alpha[:, :, None]))
     
   
     
     outputRegion[:] = np.clip(blended, 0, 255).astype(np.uint8)
    
  
     
   
    # renderMosaic - Renders all tiles from the container onto the output canvas.
    # precondition: Tile container contains the tiles to be rendered.
    # postcondition: Completed mosaic image is returned.
    def renderMosaic(self, tileContainer):
        self.initalizeCanvas()
        
        
                     #llop through all tiles
    
        for i in range(tileContainer.getTileCount()): 
            tile = tileContainer.getTile(i)
            self.renderTile(tile)
           # tile.saveOutput()
        return self.outputImage
    
    # saveOutput - Saves the rendered mosaic image to a file.
    # precondition: Output image has been generated and a valid file path is provided.
    # postcondition: Image is saved to the specified file path.
    def saveOutput(self, file):
     cv2.imwrite(file, self.outputImage)