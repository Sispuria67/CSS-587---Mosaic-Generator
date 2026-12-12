import cv2
import numpy as np


class MosaicRender: 
    def __init__(self, sourceImage):
        self.sourceImage = sourceImage
        self.outputImage = None
       


    def initalizeCanvas(self):
        self.outputImage = self.sourceImage.copy()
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
     
     self.outputImage[tileY:endY, tileX:endX] = tileImage
     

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