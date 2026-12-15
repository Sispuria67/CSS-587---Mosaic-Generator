import cv2
import numpy as np



class Tile:
    def __init__(self, tile, x, y, width, height):

     self.x = x
     self.y = y 
     self.tile = tile 

     self.width = width 
     self.height = height 
     self.orientation = 0
     
     self.mask = np.full((height, width), 255, dtype = np.uint8)
     self.renderMask= self.mask.copy()


#store image in tile 
    def loadTile(self, file): 
        #read file 
        self. tile = cv2.imread(file)
        return self.tile 
    
    def rotateTile(self, angle):
     
     #center of tile 

     if self.width == self.height: 
         
     
         originalWidth = self.width
         originalHeight = self.height
     
         tileCenter = (self.width/2,  self.height/2 )
         angleDegrees = np.degrees(angle)
         
         rotationMatrix = cv2.getRotationMatrix2D(tileCenter, angleDegrees, 1.0)
         
        
         cosValue = abs(rotationMatrix[0, 0])
         sinValue = abs(rotationMatrix[0, 1])
         newWidth = int(np.ceil(originalHeight * sinValue + originalWidth 
                                * cosValue ))
         newHeight = int(np.ceil(originalHeight * cosValue + originalWidth
                                 *sinValue))
         
         
         scale = 4
         highWidth= newWidth * scale
         highHeight = newHeight * scale 
         
         highTile=cv2.resize(self.tile, (originalWidth * scale, originalHeight * scale), 
                               interpolation=cv2.INTER_CUBIC)
         
         highMask=cv2.resize(self.mask, (originalWidth * scale, originalHeight * scale), 
                               interpolation=cv2.INTER_NEAREST)
         
         
         highCenter = (tileCenter[0] * scale, tileCenter[1] *scale)
         
         highMatrix = cv2.getRotationMatrix2D(highCenter, angleDegrees, 1.0)
         
         highMatrix[0, 2]+= highWidth /2 - highCenter[0]
         highMatrix[1, 2] += highHeight /2 - highCenter[1]
         
         
         rotatedHighTile = cv2.warpAffine(highTile, highMatrix, (highWidth, highHeight), flags= cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
                  
         rotatedHighMask=cv2.warpAffine(highMask, highMatrix, (highWidth, highHeight), flags= cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
         
         self.tile = cv2.resize(rotatedHighTile, (newWidth, newHeight), interpolation=cv2.INTER_AREA)
         
         self.renderMask=cv2.resize(rotatedHighMask, (newWidth, newHeight), interpolation=cv2.INTER_AREA)
         
         self.mask= np.where(self.renderMask >128, 255, 0).astype(np.uint8)
         
        # rotationMatrix[0, 2] += newWidth /2 -tileCenter[0]
        # rotationMatrix[1, 2] += newHeight /2 -tileCenter[1]
         
        # self.tile = cv2.warpAffine(self.tile, rotationMatrix, (newWidth, newHeight), 
       #  borderMode = cv2.BORDER_REPLICATE)
         
        
          
         #self.mask = cv2.warpAffine(self.mask, rotationMatrix, (newWidth, newHeight), 
                                 #   flags = cv2.INTER_NEAREST,
                                  #  borderMode = cv2.BORDER_CONSTANT, 
                                  #  borderValue=0)
            #                      
        

         #rotatedMask = cv2.warpAffine(self.mask, rotationMatrix, (newWidth, newHeight)
                                    #  , flags = cv2.INTER_NEAREST, 
                                     # borderMode=cv2.BORDER_CONSTANT, 
                                    #  borderValue=(0, 0, 0))
         
         #self.mask = np.where(self.renderMask>= 128, 255, 0 ).astype(np.uint8)          
     
         
         

         
         
               
                                      
         self.orientation = angle
         self.x = int(round(self.x - (newWidth - originalWidth)/ 2))
         self.y = int(round(self.y - (newHeight - originalHeight)/2))    
             # print("original tile size:", originalWidth, originalHeight)
              
             # print("Rotated boudningbox: ", newWidth, newHeight)
         self.width =newWidth 
         self.height =newHeight
         

         
         return self.tile 
         
        #rotationMatrix = cv2.getRotationMatrix2D(tileCenter, angleDegrees, 1.0 )
              
        
     
     #rotate 
    # self.tile = cv2.rotate(self.tile, cv2.ROTATE_90_CLOCKWISE)
     
     #rotation matrix 
     
     angleDegrees = np.degrees(angle)
     tileCenter = (self.width/2,  self.height/2 )
     originalWidth = self.width
     originalHeight = self.height
     
     rotationMatrix = cv2.getRotationMatrix2D(tileCenter, angleDegrees, 1.0 )
     
     #dimensins to fit rotated tile 
     cosValue = abs(rotationMatrix[0, 0])
     sinValue = abs (rotationMatrix[0, 1])
     
     newWidth = int(np.ceil(originalHeight * sinValue + originalWidth * 
                            cosValue))
     
     newHeight = int(np.ceil(originalHeight * cosValue + originalWidth * sinValue))
     
     
     #center rile on laregr canvas 
     rotationMatrix[0, 2] += newWidth /2 - tileCenter[0]
     rotationMatrix[1, 2] += newHeight /2 - tileCenter[1]
     #rotato tile 
     self.tile = cv2.warpAffine(self.tile, rotationMatrix,  (newWidth, newHeight), borderMode=cv2.BORDER_REPLICATE)
     
     
     self.renderMask = cv2.warpAffine(self.mask, rotationMatrix, (newWidth, newHeight), flags= cv2.INTER_LINEAR, 
                                borderMode= cv2.BORDER_CONSTANT, borderValue=0)
     self.mask=np.where(self.renderMask > 128, 255, 0).astype(np.uint8)
     self.x = int(round(self.x - (newWidth - originalWidth)/2))
     self.y = int(round(self.y - (newHeight - originalHeight)/2))
     
     
    # print("original tile size:", originalWidth, originalHeight)
     
    # print("Rotated boudningbox: ", newWidth, newHeight)
     self.width =newWidth 
     self.height =newHeight
     
     self.orientation = angle 
     
     
     
     #return tile 
     
     return self.tile

    def resizeTile(self, width, height): 
     
     #use resize emthod 
     
     self.tile = cv2.resize(self.tile, (width,height))
     
     self.width = width 
     self.height = height 
     
     self.mask = cv2.resize(self.mask, (width, height), interpolation=cv2.INTER_NEAREST)
     
     self.renderMask = cv2.resize(self.renderMask, (width, height), interpolation=cv2.INTER_LINEAR)
     return self.tile 

    def getTile(self): 
     return self.tile 


