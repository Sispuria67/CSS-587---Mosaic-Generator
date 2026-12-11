import cv2


class Tile:
    def __init__(self, tile, x, y, width, height):

     self.x = x
     self.y = y 
     self.tile = tile 

     self.width = width 
     self.height = height 


#store image in tile 
    def loadTile(self, file): 
        #read file 
        self. tile = cv2.imread(file)
        return self.tile 

    def rotateTile(self):
     
     #center of tile 
     tileCenter = self.x + self.y /2 
     
     #rotate 
     
     #return tile 
     
     return self.tile

    def resizeTile(self): 
     
     #use resize emthod 
     
     self.tile = cv2.resize(self.tile)
     
     return self.tile 

    def getTile(self): 
     return self.tile 


