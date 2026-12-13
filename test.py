import cv2 
import os 
import numpy as np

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
generate = MosaicGenerator(None)

generate.loadImage()
mosaic = generate.generateMosaic(50)
print("Tiles placed", generate.tileContainer.getTileCount())

sourceImage = cv2.imread("Assets/Images/lena.jpg")
tileImage = sourceImage[50:100, 50:100].copy()
tile = Tile(tileImage, 50, 50, 100, 100)

for i in range(min(10, generate.tileContainer.getTileCount())):
    tile = generate.tileContainer.getTile(i)
    
    print("Tile:", i, "Pos", (tile.x, tile.y), "Orientation", round(np.degrees(tile.orientation), 2), "degrees")

cv2.imshow("GVR rorted mosaic", mosaic)
generate.saveMosaic()

#tileAngle = np.radians(45)
#rotatedTile = tile.rotateTile(tileAngle)

#cv2.imshow("Orihinal", tile.orientation)
#cv2.imshow("Rotated", rotatedTile)


#print ("TIle orirnation", tile.orientation)
#print("Rotated tile", rotatedTile.shape)


#container = TileContainer()

#container.addTiles(tile)

#generate = MosaicGenerator(None)
#generate.loadImage()
#mosaic = generate.generateMosaic()



#render = MosaicRender(sourceImage)

#outputImage = render.renderMosaic(container)

#render.saveOutput("renderingTest.jpg")


#cv2.imshow("mosaic image", mosaic)

#cv2.imshow("ouput image", outputImage)

#print("# tiles", container.getTileCount())

#cv2.imshow("tile", tile)
#cv2.imwrite("mosaic image", outputImage)
cv2.waitKey(0)


#print(tile.getTile)


#container.addTiles(tile2)
#container.addTiles(tile3)
#container.addTiles(tile4)

