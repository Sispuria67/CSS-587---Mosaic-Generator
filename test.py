import cv2 
import os 

from TileContainer import TileContainer 
from Tile import Tile 
from MosaicRender import MosaicRender
from MosaicGenerator import MosaicGenerator

#tile = Tile(None, 50, 50, 100, 100)
#tile2 = Tile(None, 60, 60, 90, 100)
#tile3 = Tile(None, 60, 30, 10, 100)
#tile4 = Tile(None, 50, 140, 100, 10)



#Tile.loadTile(tile, "Assets/Images/lena.jpg")

#container = TileContainer()
#container.addTiles(tile)

sourceImage = cv2.imread("Assets/Images/lena.jpg")
tileImage = sourceImage[50:100, 50:100].copy()
tile = Tile(tileImage, 200, 200, 50, 50)


container = TileContainer()

container.addTiles(tile)

#generate = MosaicGenerator(None)
#generate.loadImage()
#mosaic = generate.generateMosaic()



render = MosaicRender(sourceImage)

outputImage = render.renderMosaic(container)

render.saveOutput("renderingTest.jpg")


#cv2.imshow("mosaic image", mosaic)

cv2.imshow("ouput image", outputImage)

print("# tiles", container.getTileCount())

#cv2.imshow("tile", tile)
#cv2.imwrite("mosaic image", outputImage)
cv2.waitKey(0)


#print(tile.getTile)


#container.addTiles(tile2)
#container.addTiles(tile3)
#container.addTiles(tile4)

