import cv2


class Tile:
    def __init__(self, tile, x, y, width, height):

     self.x = x
     self.y = y 
     self.tile = tile 

     self.width = width 
     self.height = height 
     self.orientation = 0


#store image in tile 
    def loadTile(self, file): 
        #read file 
        self. tile = cv2.imread(file)
        return self.tile 
    def rotateTile(self):
     
     #center of tile 
     #tileCenter = self.width/2 + self.height /2 
     
     
     
     #rotate 
     self.tile = cv2.rotate(self.tile, cv2.ROTATE_90_CLOCKWISE)
     
     self.width = self.width 
     self.height = self.height
     
     
     #return tile 
     
     return self.tile

    def resizeTile(self, width, height): 
     
     #use resize emthod 
     
     self.tile = cv2.resize(self.tile, (width,height))
     
     self.width = width 
     self.height = height 
     
     return self.tile 

    def getTile(self): 
     return self.tile 


