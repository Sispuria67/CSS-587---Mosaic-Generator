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
     
    



    def createTiles(self, tileSize):
        
        #get image height and width 
        imageHeight, imageWidth= self.sourceImage.shape[:2]
        
        attemptedTiles = 0
        acceptedTiles = 0
        
        
        #get tile height and width 
       # tileHeight, tileWidth= self.tileImage.shape[:2]
        
        for i in range(0, imageHeight, tileSize):
            for j in range(0, imageWidth ,tileSize):
                
                tileImage = self.sourceImage[i:min(i+ tileSize, imageHeight), 
                                             j:min(j+ tileSize, imageWidth)].copy()
                
                tileHeight, tileWidth = tileImage.shape[:2]
                
                tile =Tile (tileImage, j, i, tileWidth, tileHeight)
                
                attemptedTiles +=1
                
                #check if tile already exists
                if self.tilePlacement.placeTile(tile):
                    self.tileContainer.addTiles(tile)
                    acceptedTiles +=1
       # print("tiles attemp", attemptedTiles)
       # print("tiles accepted", acceptedTiles)
       # print("tiles rejected", attemptedTiles - acceptedTiles)
        
        acceptanceRate = (acceptedTiles/attemptedTiles) * 100 
        print("Acceptance rate", round(acceptanceRate, 2), "%")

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

    def generateMosaic(self, tileSize = 50): 
        self.initializeMosaic()
        self.createTiles(tileSize)
        
        self.mosaicImage = self.renderer.renderMosaic(self.tileContainer)
        return self.mosaicImage
        
    def saveMosaic(self):
      cv2.imwrite("finalMosaic.jpg", self.mosaicImage)