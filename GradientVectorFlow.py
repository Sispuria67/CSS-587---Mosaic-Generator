# GradientVectorFlow.py
# This class calculates image gradients and generates a Gradient Vector Flow (GVF) field
# to identify important image edges and guide tile placement in artificial mosaic generation.
#
# Author: Sado Iman 

import cv2 
import numpy as np
# GradientVectorFlow - This class calculates image gradients, generates a 
# Gradient Vector Flow (GVF) field, and identifies important image edges 
# for guiding tile placement in artificial mosaic generation.
#
# The class uses Roberts operators to calculate image gradients, iteratively
# updates the GVF vector fields, and applies non-maximum suppression and 
# thresholding to identify strong and weak edges.

class GradientVectorFlow:
    
    # __init__ - This method initializes the image and the variables used 
    # to store gradient information, GVF fields, and detected edges.
    # precondition: A source image must be provided.
    # postcondition: The source image is stored and all calculation variables 
    # are initialized to None.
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
       

   # computeGradient - This method calculates the horizontal and vertical 
    # image gradients by applying the Roberts cross operators.
    # precondition: The source image must exist and be a valid image.
    # postcondition: The horizontal and vertical gradient arrays are calculated
    # and stored in gradientX and gradientY.
    def computeGradient(self):
           
        #roberts kernel uses a 2x2 array, 1, 0, 0, -1 and 0, 1, -1, 0  
       roberts_X=  np.array([[1, 0], [0, -1]])
       roberts_Y=  np.array([[0, 1], [-1, 0]])
       
       
        #apply roberts kernel to the image
       self.gradientX = cv2.filter2D(self.sourceImage, cv2.CV_64F, roberts_X)
       self.gradientY = cv2.filter2D(self.sourceImage, cv2.CV_64F, roberts_Y)
    
  

    # calculateGradientMagnitude - This method calculates the magnitude 
    # of the image gradients using the horizontal and vertical components.
    # precondition: The horizontal and vertical gradients must be calculated.
    # postcondition: The gradient magnitude is calculated and stored.
    def calculateGradientMagnitude(self):
        #magntide is sqrt(gradient_x^2 + gradient_y^2)
     
     gradientXSquared = np.power(self.gradientX, 2)
     gradientYSquared = np.power(self.gradientY, 2)
    
     self.gradientMagnitude=  np.sqrt(gradientXSquared +  gradientYSquared)
     
     #print(int(gradientMagnitude))
  
    # updateVectorFields - This method updates the horizontal and vertical 
    # GVF fields using the Laplacian, edge gradients, and smoothing parameter.
    # precondition: The GVF fields, edge gradients, and Laplacian values must 
    # be initialized or calculated.
    # postcondition: The horizontal and vertical GVF fields are updated.
    def updateVectorFields(self, mu, increment): 
         laplacianHorizontal,  laplacianVertical = self.calculateLaplacian()
         
         #squared edge map grad mag 
         squaredEdge = (pow(self.edgeGradientHorizontal, 2) + pow(self.edgeGradientVertical,2))
         
         
         #new horzinal, verical vextor field 
         updatedHorizontal = self.horizontalField + increment * (mu * laplacianHorizontal - squaredEdge * (self.horizontalField - self.edgeGradientHorizontal))
         updatedVertical = self.verticalField + increment * (mu * laplacianVertical - squaredEdge * (self.verticalField - self.edgeGradientVertical))
         
    
         self.horizontalField = updatedHorizontal 
         self.verticalField = updatedVertical
         
         
    
    # calculateDirection - This method calculates the initial gradient 
    # direction at each pixel using the horizontal and vertical gradients.
    # precondition: The horizontal and vertical gradients must be calculated.
    # postcondition: The gradient direction angles are stored in gradientDirection.
    def calculateDirection(self): 
        #cakuclate the gradient direction agnel since we have Gx (horizonatl) and Gy (veritical)
        #formula is theta = arctangent(gy, gx)
        
                        # 2 means 2 parameters 
      self.gradientDirection = np.arctan2 (self.gradientY, self.gradientX)
        
        
    # getGradientDirection - This method returns the calculated image gradient 
    # direction array.
    # precondition: The gradient direction must have been calculated.
    # postcondition: The gradient direction array is returned.
    def getGradientDirection(self): 
        return self.gradientDirection
    
    
    # getVectorFields - This method initializes the horizontal and vertical 
    # GVF fields using copies of the edge gradient components.
    # precondition: The edge gradient components must be calculated.
    # postcondition: The horizontal and vertical vector fields are initialized.
    
    def getVectorFields(self):
       self.horizontalField = self.edgeGradientHorizontal.copy()
       self.verticalField = self.edgeGradientVertical.copy()
    
    
    # gvfAlgorithm - This method calculates the GVF fields by repeatedly 
    # updating the horizontal and vertical vector fields.
    # precondition: The gradient magnitude must be calculated.
    # postcondition: The horizontal and vertical GVF fields are iteratively updated.
    def gvfAlgorithm(self, mu =0.2, iterations =60, step =0.01): 
        #implement algorithm for GVF
      

        

        
        if self.gradientMagnitude is None: 
            raise ArithmeticError ("Gradient magnitude needs to be caluclated first")
        
        self.calculateEdgeGradients()
        self.getVectorFields()
        
        initialHorizontal = self.horizontalField.copy()
        initialVertical = self.verticalField.copy()
        
        
        
        
        #need to solve it iterativley 
        
        for i in range(iterations):
            self.updateVectorFields(mu, step)
           
     
    # calculateEdgeGradients - This method calculates normalized edge gradients 
    # from the horizontal and vertical image gradients.
    # precondition: The horizontal and vertical image gradients must be calculated.
    # postcondition: The horizontal and vertical edge gradient components are stored.    
    def calculateEdgeGradients(self):
        
        edgeMagnitude = np.maximum(np.abs(self.gradientX), np.abs(self.gradientY))
        edge = cv2.normalize(edgeMagnitude, None, 0, 1, cv2.NORM_MINMAX)
        
        self.edgeGradientVertical, self.edgeGradientHorizontal = np.gradient(edge)
    
    # calculateLaplacian - This method calculates the Laplacian of the 
    # horizontal and vertical GVF fields.
    # precondition: The horizontal and vertical GVF fields must be initialized.
    # postcondition: The calculated Laplacian arrays are returned.
    def calculateLaplacian(self):
         #calculate laplacian
            laplacianHorizontal = cv2.Laplacian(self.horizontalField, cv2.CV_64F)
            laplacianVertical = cv2.Laplacian(self.verticalField, cv2.CV_64F)
            
            return laplacianHorizontal, laplacianVertical
    
    # calculateGVFDirection - This method calculates the direction of the 
    # GVF vector at each pixel using the horizontal and vertical GVF components.
    # precondition: The horizontal and vertical GVF fields must be calculated.
    # postcondition: The GVF direction angles are stored and returned.  
    def calculateGVFDirection(self): 
        #implement equation atan2(v, u)
        self.gvfDirection = np.arctan2(self.verticalField, self.horizontalField)   
        return self.gvfDirection 

    # getGVFDirection - This method returns the calculated GVF direction array.
    # precondition: The GVF direction must have been calculated.
    # postcondition: The GVF direction array is returned.
    def getGVFDirection(self):
        return self.gvfDirection
    
    # nonMaximumSuppression - This method suppresses GVF magnitude values 
    # that are not local maxima along the GVF direction to refine detected edges.
    # precondition: The horizontal and vertical GVF fields must be calculated.
    # postcondition: The suppressed GVF magnitude is stored in nmsMagnitude and returned.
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
                    neighbor1 = gvfMagnitude[i-1, j-1]
                    neighbor2 = gvfMagnitude[i+1, j+1]
                    
                elif direction < 112.5  :
                    neighbor1  = gvfMagnitude[i-1, j]
                    neighbor2 = gvfMagnitude[i+1,j ] 
                    
                else: 
                    neighbor1 = gvfMagnitude [i-1, j+1]
                    neighbor2 = gvfMagnitude[i + 1, j-1]
                    
                if current >= neighbor1 and current >= neighbor2: 
                   suppressed[i, j] = current 
                
        self.nmsMagnitude = suppressed
        return self.nmsMagnitude             
     
     
    # applyThresholds - This method classifies the normalized NMS magnitude 
    # values into strong and weak edge regions using high and low thresholds.
    # precondition: Non-maximum suppression must have been performed, and the 
    # high threshold must be greater than the low threshold.
    # postcondition: Strong and weak edge masks are stored and returned.               
    def applyThresholds(self, highThreshold = 0.20, lowThreshold = 0.10)  :    
        if self.nmsMagnitude is None: 
            raise ArithmeticError
        
        normalizedNMS = cv2.normalize(self.nmsMagnitude, None, 0, 1, cv2.NORM_MINMAX)
        
        if highThreshold <= lowThreshold: 
            raise ValueError
        
        self.strongEdges = normalizedNMS>= highThreshold
        
        self.weakEdges = ((normalizedNMS >= lowThreshold) & (normalizedNMS < highThreshold))
       # self.weakEdges = normalizedNMS > lowThreshold          
        return self.strongEdges, self.weakEdges                  
                    

