import cv2 
import numpy as np

class GradientVectorFlow:

    def __init__(self, sourceImage):
       self.sourceImage = sourceImage
       self.gradientX = None 
       self.gradientY = None 
       self.gradientDirection = None 
       self.gradientMagnitude = None  
       self.horizontalField = None 
       self.verticalField = None 
       self.edgeGradientHorizontal = None
       self.edgeGradientVertical = None
       self.gvfDirection = None
       self.nmsMagnitude = None 
       self.strongEdges = None 
       self.weakEdges = None 
       

  #calculate x and y gradients 
  #use roberts kernel 
    def computeGradient(self):
           
        #roberts kernel uses a 2x2 array, 1, 0, 0, -1 and 0, 1, -1, 0  
       roberts_X=  np.array([[1, 0], [0, -1]])
       roberts_Y=  np.array([[0, 1], [-1, 0]])
       
       
        #apply roberts kernel to the image
       self.gradientX = cv2.filter2D(self.sourceImage, cv2.CV_64F, roberts_X)
       self.gradientY = cv2.filter2D(self.sourceImage, cv2.CV_64F, roberts_Y)
    
  


    def calculateGradientMagnitude(self):
        #magntide is sqrt(gradient_x^2 + gradient_y^2)
     
     gradientXSquared = np.power(self.gradientX, 2)
     gradientYSquared = np.power(self.gradientY, 2)
    
     self.gradientMagnitude=  np.sqrt(gradientXSquared +  gradientYSquared)
     
     #print(int(gradientMagnitude))
  
    def updateVectorFields(self, mu, increment): 
         laplacianHorizontal,  laplacianVertical = self.calculateLaplacian()
         
         #squared edge map grad mag 
         squaredEdge = (pow(self.edgeGradientHorizontal, 2) + pow(self.edgeGradientVertical,2))
         
         
         #new horzinal, verical vextor field 
         updatedHorizontal = self.horizontalField + increment * (mu * laplacianHorizontal - squaredEdge * (self.horizontalField - self.edgeGradientHorizontal))
         updatedVertical = self.verticalField + increment * (mu * laplacianVertical - squaredEdge * (self.verticalField - self.edgeGradientVertical))
         
         
        
         
         self.horizontalField = updatedHorizontal 
         self.verticalField = updatedVertical


    def calculateDirection(self): 
        #cakuclate the gradient direction agnel since we have Gx (horizonatl) and Gy (veritical)
        #formula is theta = arctangent(gy, gx)
        
                        # 2 means 2 parameters 
      self.gradientDirection = np.arctan2 (self.gradientY, self.gradientX)
        

    def getGradientDirection(self): 
        return self.gradientDirection
    
    
    def getVectorFields(self):
       self.horizontalField = self.edgeGradientHorizontal.copy()
       self.verticalField = self.edgeGradientVertical.copy()
    
    
    def gvfAlgorithm(self, mu =0.2, iterations =60, step =0.01): 
        #implement algorithm for GVF
      

        

        
        if self.gradientMagnitude is None: 
            raise ArithmeticError ("Gradient mag needs to be caluclated first")
        
        self.calculateEdgeGradients()
        self.getVectorFields()
        
        initialHorizontal = self.horizontalField.copy()
        initialVertical = self.verticalField.copy()
        
        
        
        
        #need to solve it iterativley 
        
        for i in range(iterations):
            self.updateVectorFields(mu, step)
        
     #DEEEELEEEEREEEEEEEEE
        print("Horizontal field min/max:",
            np.min(self.horizontalField), np.max(self.horizontalField))

        print("Vertical field min/max:",
             np.min(self.verticalField), np.max(self.verticalField))

        print("Horizontal field standard deviation:",
             np.std(self.horizontalField))

        print("Vertical field standard deviation:",
             np.std(self.verticalField))
           
       
    def calculateEdgeGradients(self):
        
        edgeMagnitude = np.maximum(np.abs(self.gradientX), np.abs(self.gradientY))
        edge = cv2.normalize(edgeMagnitude, None, 0, 1, cv2.NORM_MINMAX)
        
        self.edgeGradientVertical, self.edgeGradientHorizontal = np.gradient(edge)
    
    def calculateLaplacian(self):
         #calculate laplacian
            laplacianHorizontal = cv2.Laplacian(self.horizontalField, cv2.CV_64F)
            laplacianVertical = cv2.Laplacian(self.verticalField, cv2.CV_64F)
            
            return laplacianHorizontal, laplacianVertical
         
    def calculateGVFDirection(self): 
        #implement equation atan2(v, u)
        self.gvfDirection = np.arctan2(self.verticalField, self.horizontalField)   
        return self.gvfDirection 

    def getGVFDirection(self):
        return self.gvfDirection
    
    def nonMaximumSuppression(self):
        #cac]lcuate magnituse
        gvfMagnitude = np.sqrt(self.horizontalField **2 + self.verticalField **2)
        
        #degree of gvf field 
        angle = np.degrees(np.arctan2(self.verticalField, self.horizontalField))
        
        #convert nagevtice angles 
        angle = (angle + 180) % 180
        
        height, width = gvfMagnitude.shape
        suppressed = np.zeros((height, width), dtype = np.float64)
        
        
        #loop throufh each pixel 
        for i in range (1, height -1):
            for j in range (1, width -1):
                
                direction = angle [i, j]
                current = gvfMagnitude[i, j]
                
                #select neighboring pixels in gvf direction 
                if direction <22.5 or direction >= 157.5:
                    neighbor1 = gvfMagnitude[i, j-1]
                    neighbor2 = gvfMagnitude[i, j+1]
                    
                elif direction < 67.5: 
                    neighbor1 = gvfMagnitude[i-1, j+1]
                    neighbor2 = gvfMagnitude[i+1, j-1]
                    
                elif direction < 112.5  :
                    neighbor1  = gvfMagnitude[i-1, j]
                    neighbor2 = gvfMagnitude[i+1,j ] 
                    
                else: 
                    neighbor1 = gvfMagnitude [i-1, j-1]
                    neighbor2 = gvfMagnitude[i + 1, j+1]
                    
                if current >= neighbor1 and current >= neighbor2: 
                   suppressed[i, j] = current 
                
        self.nmsMagnitude = suppressed
        return self.nmsMagnitude             
                    
    def applyThresholds(self, highThreshold = 0.20, lowThreshold = 0.10)  :    
        if self.nmsMagnitude is None: 
            raise ArithmeticError
        
        normalizedNMS = cv2.normalize(self.nmsMagnitude, None, 0, 1, cv2.NORM_MINMAX)
        
        if highThreshold <= lowThreshold: 
            raise ValueError
        
        self.strongEdges = normalizedNMS>= highThreshold
        
        self.weakEdges = ((normalizedNMS >= lowThreshold) & (normalizedNMS < highThreshold))
                          
        return self.strongEdges, self.weakEdges                  
                    
        



# main mehtod to run 

  # Testing input image 
#img = cv2.imread("Assets/Images/lena.jpg")


     #convert img grayscle, 0 for gray 
#gray_image = cv2.imread("Assets/Images/lena.jpg", 0)






#cv2.imshow("image", gray_image)
#cv2.waitKey(0)



#gvf =GradientVectorFlow(gray_image)


#test gradients 
#gvf.computeGradient()

#gvf.calculateGradientMagnitude()

#run gvf
#gvf.gvfAlgorithm()

#gvf.calculateDirection()

#gvf.calculateGVFDirection()

#cv2.imshow("gradoient vertical", gvf.gradientY)
#cv2.imshow("gradoient horizonatal", gvf.gradientX)



#test magnitude
#gvfMagnitude = np.sqrt(np.power(gvf.horizontalField, 2) + np.power(gvf.verticalField, 2))
#cv2.imshow("gradoient magnitude", gvf.gradientMagnitude)

#gvfOutput = cv2.normalize (gvfMagnitude, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

#directionOutput = cv2.normalize(gvf.getGradientDirection(), None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

#gvfDirectionOutput =  cv2.normalize(gvf.getGVFDirection
                                    #(), None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

#test direction 
#gvf.calculateDirection()
#cv2.imshow("gradoient direction", gvf.getGradientDirection())
#cv2.imshow("gradoient direction", directionOutput)
#
# cv2.imshow("gradoient mangnitude",gvfOutput)
#cv2.imshow("GVF directions", gvfDirectionOutput)


#cv2.waitKey(0)

