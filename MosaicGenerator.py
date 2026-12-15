import cv2
import numpy as np
import random 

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
        self.strongEdges = None 
        self.weakEdges = None 
        
       


    def loadImage(self):
     img = cv2.imread("Assets/Images/bothell.jpg")
     resized = cv2.resize(img, (667, 667), interpolation = cv2.INTER_CUBIC)
     self.sourceImage = (resized)
     
    



    def createTiles(self, tileSize):
        
        #get image height and width 
        imageHeight, imageWidth= self.sourceImage.shape[:2]
        
        #rng = np.random.default_rng(42)
        
        attemptedTiles = 0
        acceptedTiles = 0
        
        
        
       # positions = [(i, j) for i in range(imageHeight - tileSize + 1)
        #for j in range(imageWidth - tileSize + 1)]
        #random.Random(42).shuffle(positions)
       # positions = []  

       # for i in range(imageHeight - tileSize + 1,):
          #  rowOffset = (tileSize // 2) if i % (tileSize * 2) >= tileSize else 0  
         #   for j in range(rowOffset, imageWidth - tileSize + 1, tileSize):  
              #  positions.append((i, j))  
              
        positions = []    
        
        for i in range(imageHeight - tileSize +1): 
            for j in range(imageWidth - tileSize + 1):
                positions.append((i, j))
      
        #random.Random(42)
        # .shuffle(positions)
       # print("tile size", tileSize)
        
       
        
        print("tile size:", tileSize)
        
        #get tile height and width 
       # tileHeight, tileWidth= self.tileImage.shape[:2]
        
      #  for i in range(imageHeight - tileSize + 1):
            
            #rowOffset = tileSize //2 if (i //tileSize) %2 else 0 
           # for j in range(imageWidth - tileSize+ 1):
        for i, j in positions:         
                tileImage = self.sourceImage[i:i + tileSize, j:j + tileSize].copy()
               # tileX = max(0, j)
               # tileY = i 
                #placed = False 
                
                tileHeight, tileWidth = tileImage.shape[:2]
                tile =Tile (tileImage, j, i, tileWidth, tileHeight)
               # tile.orientation = 0
                attemptedTiles +=1
                
              
               
                
                #check if tile already exists
                if self.tilePlacement.placeTile(tile):
                    self.tileContainer.addTiles(tile)
                    acceptedTiles +=1
        print("raster attemp", attemptedTiles)
        print("raster accepted", acceptedTiles)
        print("rasters rejected", attemptedTiles - acceptedTiles)
        
        acceptanceRate = (acceptedTiles/attemptedTiles) * 100 if attemptedTiles > 0 else 0 
        print("Raster fill Acceptance rate", round(acceptanceRate, 2), "%")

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

#5x5 tile size
    def generateMosaic(self, tileSize = 5): 
        self.initializeMosaic()
  
        
        self.createEdgeTiles(tileSize)
        edgeCoverage=self.tilePlacement.calculateCoverage()
        print("edge stage coverage", edgeCoverage)
        print("edge stage tile coutn", len(self.tilePlacement.tilesPlaced))
        
        print("container after egde place", self.tileContainer.getTileCount())
    
        
        boundsBefore = self.tilePlacement.boundsRejected
        overlapBefore = self.tilePlacement.overlapRejected
        
      #  self.tilePlacement.printAvailableSpace()
        
        
        self.createTiles(tileSize)
        
        
        
       # self.tilePlacement.saveAvailableSpace()
        
        print("raser boudns rejected", self.tilePlacement.boundsRejected - boundsBefore)
        print("raster overlp rejected", self.tilePlacement.overlapRejected -overlapBefore)
        print("contianer afte raster fil",self.tileContainer.getTileCount() )
        
        print("Pplacement lsit cout", len(self.tilePlacement.tilesPlaced))
        
        
        self.mosaicImage = self.renderer.renderMosaic(self.tileContainer)
        #self.tilePlacement.calculateFractionalOverlap()
        
        coverage = self.tilePlacement.calculateCoverage()
      #  self.tilePlacement.calculateFractionalCoverage()
        print('Image coverage', round(coverage, 2), "%")
        
        
        return self.mosaicImage
    
    
    def createEdgeTiles(self,tileSize): 
        edgeCoordinates = np.argwhere(self.strongEdges)
        
        totalMaximumRejected = 0 
        totalDirectionRejected = 0 
        totalProgressRejected = 0 
        
        totalChainLength = 0 
        
        longestChain = 0 
        
        edgeCoordinates = sorted( edgeCoordinates, key= lambda point:self.gradientFlow.nmsMagnitude[point[0], point[1]],  reverse = True)
       
        imageHeight, imageWidth = self.sourceImage.shape[:2]
        
        #limit candidates, prvent too many placment attemps 
        #maxCandidates = ((imageHeight//tileSize) * (imageWidth //tileSize))
        
       # edgeCoordinates = edgeCoordinates[:maxCandidates]
        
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

        print("edge tiles placed:", len(angles))
        print("uniue orientations:", len(np.unique(np.round(angles, 2))))
        print("min angle:", np.degrees(min(angles)) if angles else 0)
        print("max angle:", np.degrees(max(angles)) if angles else 0)  
        
        
        print("string edge attemos", edgeAttempted)
        print("string edge tiles acept", edgeAccepted)
        print("weak chain attemptss", chainAttempted)
        print("weak chain tiles accepted", chainAccepted)
        
        print("direction rejected", totalDirectionRejected)
        print("progres rejcted",totalProgressRejected)
        print("local max reject", totalMaximumRejected)
        
        print("total weak edge pixels traced, ", totalChainLength)
        print("longest chain lenth", longestChain)
                                    
                            
        print("edged attempt", edgeAttempted)
        print("edges accepted", edgeAccepted)
        
       # print("Chain length distru:")
        #for length in range(0, max(allChainLengths, default= 0) +1):
            #print("length", length, allChainLengths.count(length))
    
    
    def placeEdgeTileAt(self, centerY, centerX, tileSize): 
        
        imageHeight, imageWidth = self.sourceImage.shape[:2]
        
        tileX = centerX - tileSize//2
        tileY = centerY - tileSize//2
        
           #skip tules that go outise image 
        if (tileX < 0 or tileY < 0 or tileX + tileSize > imageWidth or tileY + tileSize > imageHeight): 
                return False 
    
    
        tileImage = self.sourceImage[tileY: tileY + tileSize, tileX:tileX + tileSize].copy()
               # 
        tile = Tile(tileImage, tileX, tileY, tileSize, tileSize)
                
               # edgeAttempted+=1
                
                #caulcate GVF orientaion, chekc for overlap, increment edges accepted 
        if self.tilePlacement.placeTile(tile):
              self.tileContainer.addTiles(tile)
              
              return True 
                  #  edgeAccepted+=1
        return False 
    
    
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
                        # if magnitude > bestMagnitude: 
                           #  bestMagnitude = magnitude 
                            # bestCandidate = (y, x)
                             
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
         
         
                         
        
        
    def saveMosaic(self):
        
        if self.mosaicImage is None: 
            return False 
        
      
        saved =  cv2.imwrite("FinalMosaic.jpg", self.mosaicImage)
        
        if saved : 
            print("mosaci saved")
            return True
            
        else: 
            print("mosaic not saved")
            return False 
            