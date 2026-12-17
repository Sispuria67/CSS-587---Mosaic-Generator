# MosaicGenerator.py
# This class generates an artificial mosaic by using gradient analysis and GVF
# to guide edge-based tile placement, followed by raster filling to cover remaining image regions.
#
# Author: Sado Iman
import cv2
import numpy as np
import random 

from TileContainer import TileContainer 
from Tile import Tile 
from MosaicRender import MosaicRender
from TilePlacement import TilePlacement
from GradientVectorFlow import GradientVectorFlow



class MosaicGenerator: 
    # __init__ - This method initializes the variables and objects used for mosaic generation.
    # precondition: A source image must be provided.
    # postcondition: All mosaic generation variables are initialized.
    def __init__(self, sourceImage):
        self.mosaicImage = None
        self.gradientFlow =  None
        self.tilePlacement= None
        self.tileContainer = None
        self.renderer= None
        self.sourceImage = sourceImage
        self.strongEdges = None 
        self.weakEdges = None 
        
       

    # loadImage - This method loads the input image and resizes it to 667 x 667 pixels.
    # precondition: The input image must exist in the specified file location.
    # postcondition: The resized source image is stored in sourceImage.
    def loadImage(self):
     img = cv2.imread("Assets/Images/Lena.jpg")
     resized = cv2.resize(img, (667, 667), interpolation = cv2.INTER_CUBIC)
     if img is None:
         raise FileNotFoundError ("Could not load image.")
     self.sourceImage = (resized)
     
    


    # createTiles - This method attempts to place tiles in raster order to fill uncovered image regions.
    # precondition: The source image, tile placement object, and tile container must be initialized.
    # postcondition: Accepted non-overlapping tiles are added to the tile container.
    def createTiles(self, tileSize):
        
        #get image height and width 
        imageHeight, imageWidth= self.sourceImage.shape[:2]
        
        #rng = np.random.default_rng(42)
        
        attemptedTiles = 0
        acceptedTiles = 0
        

        positions = []    
        
        for i in range(imageHeight - tileSize +1): 
            for j in range(imageWidth - tileSize + 1):
                positions.append((i, j))
      
       
        for i, j in positions:         
                tileImage = self.sourceImage[i:i + tileSize, j:j + tileSize].copy()
               
                
                tileHeight, tileWidth = tileImage.shape[:2]
                tile =Tile (tileImage, j, i, tileWidth, tileHeight)
             
                attemptedTiles +=1
               
                
                #check if tile already exists
                if self.tilePlacement.placeTile(tile):
                    self.tileContainer.addTiles(tile)
                    acceptedTiles +=1
        print("Raster Attempted:", attemptedTiles)
        print("Raster Accepted", acceptedTiles)
        print("Rasters Rejected", attemptedTiles - acceptedTiles)
        
        acceptanceRate = (acceptedTiles/attemptedTiles) * 100 if attemptedTiles > 0 else 0 
        print("Raster fill Acceptance rate", round(acceptanceRate, 2), "%")


    # initializeMosaic - This method prepares the image, calculates GVF, detects edges, and initializes mosaic components.
    # precondition: A source image must be loaded.
    # postcondition: Gradient information, edge masks, tile placement, tile container, and renderer are initialized.
    def initializeMosaic(self):
        ##convert imahe to grayscale first 
        grayImage = cv2.cvtColor(self.sourceImage, cv2.COLOR_BGR2GRAY)
        
        #equalize grayscale 
        grayImage = cv2.equalizeHist(grayImage)
        
        #calcuate GVF 
        self.gradientFlow = GradientVectorFlow(grayImage)
        self.gradientFlow.computeGradient()
         
     
        self.gradientFlow.calculateGradientMagnitude()
       
        self.gradientFlow.gvfAlgorithm()
        self.gradientFlow.calculateGVFDirection()
        self.gradientFlow.nonMaximumSuppression()
        
        self.strongEdges, self.weakEdges = self.gradientFlow.applyThresholds()
        
         
        #tile container, placement 
        self.tileContainer = TileContainer()
        self.tilePlacement = TilePlacement (self.sourceImage, self.gradientFlow.horizontalField, self.gradientFlow.verticalField)
        
        #render 
        self.renderer = MosaicRender(self.sourceImage)

    # generateMosaic - This method coordinates edge-based placement, raster filling, and final mosaic rendering.
    # precondition: A valid source image and tile size must be available.
    # postcondition: The generated mosaic image is stored and returned.
    #5x5 tile size set as default 
    def generateMosaic(self, tileSize = 5): 
        self.initializeMosaic()
  
        
        self.createEdgeTiles(tileSize)
        edgeCoverage=self.tilePlacement.calculateCoverage()
      
    
        
        boundsBefore = self.tilePlacement.boundsRejected
        overlapBefore = self.tilePlacement.overlapRejected
    
        
        self.createTiles(tileSize)
        
        
        self.mosaicImage = self.renderer.renderMosaic(self.tileContainer)
      
        
        coverage = self.tilePlacement.calculateCoverage()
    
        print('Binary Image coverage:', round(coverage, 2), "%")
        
        
        return self.mosaicImage
    
    # createEdgeTiles - This method places tiles along strong edges and traces connected weak-edge regions.
    # precondition: Strong and weak edge maps and GVF fields must be calculated.
    # postcondition: Accepted edge tiles are added to the tile container.
    def createEdgeTiles(self,tileSize): 
        edgeCoordinates = np.argwhere(self.strongEdges)
        
        totalMaximumRejected = 0 
        totalDirectionRejected = 0 
        totalProgressRejected = 0 
        
        totalChainLength = 0 
        
        longestChain = 0 
        
        edgeCoordinates = sorted( edgeCoordinates, key= lambda point:self.gradientFlow.nmsMagnitude[point[0], point[1]],  reverse = True)
       
        imageHeight, imageWidth = self.sourceImage.shape[:2]
        
        
        edgeAttempted = 0 
        edgeAccepted = 0 
        chainAttempted = 0 
        chainAccepted = 0
        
        
        visitedWeak = np.zeros_like(self.weakEdges, dtype=bool)
        allChainLengths = []
        
        for y, x in edgeCoordinates: 
            
            tileX = x-tileSize//2
            tileY = y-tileSize //2
              
            edgeAttempted +=1
                        
            if self.placeEdgeTileAt(y, x, tileSize):
                    edgeAccepted+=1
            
                    (attempts, accepted, localRejected, directionRejected, progressRejected, chainLength, 
                        longest, chainLengths) = self.traceWeakEdgeChain(y, x, tileSize, visitedWeak)
            
                    allChainLengths.extend(chainLengths)
    
                    totalChainLength += chainLength
                    longestChain = max(longestChain, longest)
            
                    chainAttempted += attempts
                    chainAccepted+= accepted
            
                    totalMaximumRejected+= localRejected 
                    totalDirectionRejected += directionRejected
                    totalProgressRejected += progressRejected
            
            
        
  
        angles = [tile.orientation for tile in self.tilePlacement.tilesPlaced]

    # placeEdgeTileAt - This method creates and attempts to place a tile at a specified image coordinate.
    # precondition: The placement coordinates and tile size must be provided.
    # postcondition: The tile is added to the container if it passes boundary and overlap checks.
    def placeEdgeTileAt(self, centerY, centerX, tileSize): 
        
        imageHeight, imageWidth = self.sourceImage.shape[:2]
        
        tileX = centerX - tileSize//2
        tileY = centerY - tileSize//2
        
        if (tileX < 0 or tileY < 0 or tileX + tileSize > imageWidth or tileY + tileSize > imageHeight): 
                return False 
    
    
        tileImage = self.sourceImage[tileY: tileY + tileSize, tileX:tileX + tileSize].copy()
               
        tile = Tile(tileImage, tileX, tileY, tileSize, tileSize)
                
        if self.tilePlacement.placeTile(tile):
              self.tileContainer.addTiles(tile)
              
              return True 
                  
        return False 
    
    # traceWeakEdgeChain - This method follows connected weak-edge locations to identify additional tile placements.
    # precondition: A starting edge coordinate, tile size, and visited-edge mask must be provided.
    # postcondition: Accepted tiles and edge-chain placement statistics are returned.
    def traceWeakEdgeChain(self, startY, startX, tileSize, visitedWeak):
        
        imageHeight, imageWidth = self.sourceImage.shape[:2]
         
        attempts = 0
        accepted = 0 
        
        totalChainLength = 0 
        longestChain = 0 
        
        localMaximumRejected = 0 
        directionRejected = 0 
        progressRejected = 0 
        
        chainLengths = []
         
        for direction in [1, -1]: 
             currentY = startY
             currentX = startX
             distanceSincePlacement = 0 
             chainLength =0 
             
             for step in range(max(imageHeight, imageWidth)):
                 
                 
                 
                 u = self.gradientFlow.horizontalField[currentY, currentX]
                 v= self.gradientFlow.verticalField[currentY, currentX]
                 
                 angle = np.arctan2(v, u)
                 
                 stepX = -np.sin(angle) * direction 
                 stepY = np.cos(angle) * direction 
                 
                 predictedX = int(round(currentX + stepX))
                 predictedY = int(round(currentY + stepY))
                 
                 searchRadius = 2
                 
                 bestCandidate = None 
                 
                 bestScore = -np.inf
                 
                 for y in range(max(0, predictedY-searchRadius), min(imageHeight, predictedY 
                                          + searchRadius +1)):
                     
                     for x in range(max(0, predictedX - searchRadius), 
                                    min(imageWidth, predictedX + searchRadius +1)): 
                         
                         if not self.weakEdges[y, x] or visitedWeak[y, x]:
                             continue 
                         
                         if not self.isLocalMaximum(y, x):
                             localMaximumRejected+=1
                             continue
                         
                         movementX = x-currentX
                         movementY = y-currentY
                         movementLength = np.sqrt(movementX **2 + movementY **2)
                         
                         if movementLength ==0 or movementLength > 2.5: 
                             continue 
                         
                         movementDirectionX = movementX/movementLength
                         movementDirectionY = movementY/movementLength
                         
                         progress = movementDirectionX * stepX + movementDirectionY * stepY
                         
                         if progress <= -0.25 :
                            progressRejected+=1
                            continue 
                         magnitude = self.gradientFlow.nmsMagnitude[y, x]
                         
                         candidateU = self.gradientFlow.horizontalField[y, x]
                         candidateV = self.gradientFlow.verticalField[y, x]
                         
                         candidateAngle = np.arctan2(candidateV, candidateU)
                         candidateStepX = -np.sin(candidateAngle)
                         candidateStepY = np.cos(candidateAngle)
                         
                         alignment = abs (movementDirectionX * candidateStepX + movementDirectionY
                                          * candidateStepY)
                         
                         if alignment < np.cos(np.radians(60)): 
                             directionRejected+=1
                             continue
                         
                         distanceFromPrediction = np.sqrt((x-predictedX) **2+ (y-predictedY) **2)
                         nomralizedMag = magnitude /(self.gradientFlow.nmsMagnitude.max() + 1e-10)
                         
                         candidateScore = nomralizedMag - 0.15 * distanceFromPrediction
                         
                         if candidateScore > bestScore:
                             bestScore = candidateScore
                             bestCandidate = (y, x)
                       
                             
                 if bestCandidate is None: 
                        break 
                 
                 
                  
                 nextY, nextX = bestCandidate 
                 chainLength +=1
                 totalChainLength +=1
                 
                 longestChain= max(longestChain, chainLength)
                 
               
                 visitedWeak[nextY, nextX] = True 
                    
                 movement = np.sqrt((nextX - currentX) **2 + (nextY -currentY) **2)
                    
                 distanceSincePlacement += movement
                    
                 currentY = nextY
                 currentX = nextX
                    
                 if distanceSincePlacement  >= tileSize : 
                        attempts+=1
                        
                        if self.placeEdgeTileAt(currentY, currentX, tileSize):
                            
                            accepted+=1
                        distanceSincePlacement -= tileSize 
            
            
             chainLengths.append(chainLength)          
       
        return attempts, accepted , localMaximumRejected, directionRejected, progressRejected, totalChainLength, longestChain, chainLengths
    
    
    # isLocalMaximum - This method checks whether a pixel is a local maximum along its GVF direction.
    # precondition: GVF fields and non-maximum suppression magnitudes must be calculated.
    # postcondition: True is returned if the pixel is a local maximum; otherwise, False is returned.
    def isLocalMaximum(self, y, x) : 
         u = self.gradientFlow.horizontalField[y, x]
         v= self.gradientFlow.verticalField[y, x]
         
         magnitude = np.sqrt(u**2 + v**2)
         
         if magnitude == 0 : 
             return False
         
         directionX = u/magnitude
         directionY = v /magnitude 
         
         currentMagnitude = self.gradientFlow.nmsMagnitude[y, x]
         imageHeight, imageWidth = self.sourceImage.shape[:2]
         
         for direction in [-1, 1]:
             
             neighborX = int(round(x+direction * directionX))
             neighborY = int(round(y+direction * directionY))
             
             if (neighborX < 0 or neighborY <0 or 
                 neighborX >= imageWidth or neighborY >= imageHeight):
                 continue
             
             neighborMagnitude = self.gradientFlow.nmsMagnitude[neighborY, neighborX]
             
             if currentMagnitude < neighborMagnitude: 
                 return False 
         return True 
         
         

    # saveMosaic - This method saves the generated mosaic image to a file.
    # precondition: A mosaic image must have been generated.
    # postcondition: The mosaic is saved if successful, and the method returns the save status.   
    def saveMosaic(self):
        
        if self.mosaicImage is None: 
            return False 
        
      
        saved =  cv2.imwrite("FinalMosaic.jpg", self.mosaicImage)
        
        if saved : 
            print("Mosaic saved")
            return True
            
        else: 
            print("Mosaic not saved")
            return False 
            