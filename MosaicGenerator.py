import cv2
import numpy as np

from TileContainer import TileContainer 
from Tile import Tile 
from MosaicRender import MosaicRender
from TilePlacement import TilePlacement
from GradientVectorFlow import GradientVectorFlow


class MosaicGenerator: 
    
    def __init__(self, sourceImage):
        self.mosaicImage = None
        self.gradientFlow =  None
        self.tilePlacement= None
        self.tileContainer = None
        self.renderer= None
        self.sourceImage = sourceImage


    def loadImage(self):
     self.sourceImage = cv2.imread("Assets/Images/lena.jpg")




    def initializeMosaic(self):
        ##convert imahe to grayscale first 
        grayImage = cv2.cvtColor(self.sourceImage, cv2.COLOR_BGR2GRAY)
        
        #calcuate GVF 
        self.gradientFlow = GradientVectorFlow(grayImage)
        self.gradientFlow.computeGradient()
         
     
        self.gradientFlow.calculateGradientMagnitude()
       
        self.gradientFlow.gvfAlgorithm()
        self.gradientFlow.calculateGVFDirection()
        
         
        #tile container, placement 
        self.tileContainer = TileContainer()
        self.tilePlacement = TilePlacement (self.sourceImage, self.gradientFlow.horizontalField, self.gradientFlow.verticalField)
        
        #render 
        self.renderer = MosaicRender(self.sourceImage)

    def generateMosaic(self): 
        self.initializeMosaic()
        self.mosaicImage = self.renderer.renderMosaic(self.tileContainer)
        return self.mosaicImage
        
    def saveMosaic(self):
      cv2.imwrite("finalMosaic.jpg", self.mosaicImage)