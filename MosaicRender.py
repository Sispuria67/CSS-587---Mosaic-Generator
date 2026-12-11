import cv2
import numpy as np


class MosaicRender: 
    def __init__(self, sourceImage):
        self.sourceImage = None
        self.outputImage = None
       


    def initalizeCanvas(self):
        self.outputImage = self.sourceImage.copy()
        return self.outputImage

    def renderTile(self, tile):
     pass

    def renderMosaic(self):
        pass

    def saveOuput(self, file):
     cv2.imwrite(file, self.outputImage)