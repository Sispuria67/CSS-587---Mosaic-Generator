import cv2
import numpy as np


class MosaicRender: 
    def __init__(self, sourceImage):
        self.sourceImage = sourceImage
        self.outputImage = None
        self.gap = 0
       


    def initalizeCanvas(self):
       # self.outputImage = self.sourceImage.copy()
        self.outputImage = np.full_like(self.sourceImage, 200)
        return self.outputImage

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
     
    # originalMask = tileMask.copy()
     
    
     
    # print("orogina mask shape", tileMask.shape)
    # print("orginal mask pixels", np.count_nonzero(tileMask))
             
   #  kernel = np.ones((2, 2), np.uint8)
    # tileMask = cv2.erode(tileMask, kernel, iterations=self.gap, borderType=cv2.BORDER_CONSTANT, borderValue=0)
     
    
     
    # if np.count_nonzero(tileMask) == 0 : 
       #  tileMask = originalMask
     
     #print("Gap:", self.gap)
     #print("eroeded mask pixels", np.count_nonzero(tileMask))
     
  
             
     tileRegion = tileImage[tileStartY:tileEndY, tileStartX:tileEndX]
     
     tileMask = tile.mask.copy()
     
     maskRegion = tileMask[tileStartY:tileEndY, tileStartX:tileEndX]
     
     outputRegion = self.outputImage[startY: endY, startX: endX]
     
     #outputRegion[maskRegion > 0] = tileRegion[maskRegion > 0]
     renderMaskRegion = tile.renderMask[tileStartY: tileEndY, tileStartX:tileEndX]
     
     alpha = renderMaskRegion.astype(np.float32)/255.0   
    # alpha=(maskRegion >0 ).astype(np.float32)
     
     blended= (tileRegion.astype(np.float32) * alpha[:, :, None] + outputRegion.astype(np.float32) *
               (1.0 -alpha[:, :, None]))
     
    # outputRegion[:] = tileRegion.astype(np.float32) * alpha[:, :, None] + outputRegion.astype(np.float32) * (1.0-alpha[:, :, None]).astype(np.uint8)
     
     outputRegion[:] = np.clip(blended, 0, 255).astype(np.uint8)
    
     #self.outputImage[startY:endY, startX:endX] = tileImage[tileStartY:tileEndY, tileStartX:tileEndX]
     
    # self.outputImage[startY + self.gap: endY - self.gap,  startX + self.gap: endX - self.gap] = tileImage[tileStartY + self.gap: tileEndY - self.gap
                                                                   #  ,tileStartX + self.gap: tileStartX - self.gap]

    def renderMosaic(self, tileContainer):
        self.initalizeCanvas()
        
        
                     #llop through all tiles
    
        for i in range(tileContainer.getTileCount()): 
            tile = tileContainer.getTile(i)
            self.renderTile(tile)
           # tile.saveOutput()
        return self.outputImage
    def saveOutput(self, file):
     cv2.imwrite(file, self.outputImage)