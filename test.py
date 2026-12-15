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



#check GVF field 
generate.loadImage()
mosaic = generate.generateMosaic(tileSize = 5)

#generate.gradientFlow.nonMaximumSuppression()

#strongEdges, weakEdges = generate.gradientFlow.applyThresholds()

#strongDi = (strongEdges * 255).astype(np.uint8)
#weakDi = (weakEdges * 255).astype(np.uint8)

#cv2.imshow("Strong edge", strongDi)
#cv2.imshow("Weak edges", weakDi)


horizontalField = generate.gradientFlow.horizontalField

verticalField = generate.gradientFlow.verticalField

gvfImage = generate.sourceImage.copy()

imageHeight, imageWidth = gvfImage.shape[:2]

for i in range (10, imageHeight, 20): 
    for j in range(10, imageWidth, 20):
        
        u = horizontalField[i, j]
        v = verticalField[i, j]
        
        angle = np.arctan2(v ,u )
        
        arrow = 12
        
        endX = int(j + arrow * np.cos(angle))
        endY = int(i + arrow * np.sin(angle))
        
        cv2.arrowedLine(gvfImage, (j, i), (endX, endY), (0, 0, 255), 1, tipLength=0.3)



for i in range(min(10, generate.tileContainer.getTileCount())): 
    tile = generate.tileContainer.getTile(i)
    
    gvfAngle = np.degrees ( np.arctan2(
        generate.gradientFlow.verticalField[
            tile.y + tile.height //2, 
            tile.x + tile.width //2], 
        generate.gradientFlow.horizontalField[
            tile.y + tile.height//2, 
            tile.x +tile.width//2
        ]
    ))
    
   # print ( "tile,", i, "Gvf angle: ", round(gvfAngle, 2), 
          # "tile orienation", round(np.degrees(tile.orientation), 2))
    
#cv2.imshow("GVF field", gvfImage)

nmsDisplay = cv2.normalize(generate.gradientFlow.nmsMagnitude, None, 0, 255, 
                           cv2.NORM_MINMAX).astype(np.uint8)

cv2.imshow("GVF non max", nmsDisplay)


print("tiles accepted", generate.tileContainer.getTileCount())
print("tiles rejected", generate.tilePlacement.overlapRejected)

print("tiles attemperd", generate.tileContainer.getTileCount() + 
      generate.tilePlacement.overlapRejected + generate.tilePlacement.boundsRejected)


#print("Tiles placed", generate.tileContainer.getTileCount())

#print("rejcted b bound", generate.tilePlacement.boundsRejected)
#print("rejcted by overlap", generate.tilePlacement.overlapRejected)
#sourceImage = cv2.imread("Assets/Images/lena.jpg")
##tileImage = sourceImage[50:100, 50:100].copy()
#tile = Tile(tileImage, 50, 50, 50, 50)
#tile.rotateTile(np.radians(45))

#print("Rotare dimensions", tile.width, "x", tile.height)

#cv2.imshow("Oroginal tile", tileImage)
#cv2.imshow("rotated tile", tile.getTile())

overlap = False 

for i in range(generate.tileContainer.getTileCount()):
    tile1 = generate.tileContainer.getTile(i)
    
    for j in range(i+1, generate.tileContainer.getTileCount()):
        
        tile2 = generate.tileContainer.getTile(j)
        if (tile1.x < tile2.x + tile2.width and tile1.x
            + tile1.width > tile2.x and tile1.y < tile2.y + tile2.height and 
            tile1.y + tile1.height > tile2.y):
            overlap = True 
#print("overlap found", overlap)


imageHeight, imageWidth = generate.sourceImage.shape[:2]

allInsideImage = True 

for i in range(generate.tileContainer.getTileCount()): 
    tile = generate.tileContainer.getTile(i)
    
    if (tile.x < 0 or tile.y < 0 or tile.x + tile.width > imageWidth or 
        tile.y + tile.height >imageHeight):
        allInsideImage = False
   # print("all tiels inside image: ", allInsideImage)
    
    
#cv2.imshow("gvf roated mosaic", mosaic)
#for i in range(min(10, generate.tileContainer.getTileCount())):
  #  tile = generate.tileContainer.getTile(i)
    
 #   print("Tile:", i, "Pos", (tile.x, tile.y), "Orientation", round(np.degrees(tile.orientation), 2), "degrees")

#cv2.imshow("GVR rorted mosaic", mosaic)


#print("Final misaic saved")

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


cv2.imshow("mosaic image", mosaic)

#cv2.imshow("ouput image", outputImage)

#print("# tiles", container.getTileCount())

#cv2.imshow("tile", tile)
#cv2.imwrite("mosaic image", mosaic)


#cv2.imshow("Origianl", generate.sourceImage)

totalTilePixels =sum(np.count_nonzero(tile.mask >0 )
                      for tile in generate.tilePlacement.tilesPlaced)

coveredPixels = generate.tilePlacement.calculateCoverage()

coveredPixelCount =  round(coveredPixels/100 * imageHeight *imageWidth)

print("total indicual ile pixels:", totalTilePixels)
print("overlap diference:", totalTilePixels -coveredPixelCount)

print ("container count", generate.tileContainer.getTileCount())
print("placement count", len(generate.tilePlacement.tilesPlaced))
generate.saveMosaic()
cv2.waitKey(0)
#print(tile.getTile)


#container.addTiles(tile2)
#container.addTiles(tile3)
#container.addTiles(tile4)

