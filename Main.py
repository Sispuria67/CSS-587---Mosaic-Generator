# main.py
# This program runs the artificial mosaic generator, displays GVF and edge
# detection results, evaluates tile placement and image coverage, and saves
# the generated mosaic and supporting output images.
#
# Author: Sado Iman 

import cv2 
import os 
import numpy as np

from TileContainer import TileContainer 
from Tile import Tile 
from MosaicRender import MosaicRender
from MosaicGenerator import MosaicGenerator


generate = MosaicGenerator(None)

generate.loadImage()
tileSize = 5
mosaic = generate.generateMosaic(tileSize = tileSize)

horizontalField = generate.gradientFlow.horizontalField

verticalField = generate.gradientFlow.verticalField

magnitudeImage = np.sqrt(horizontalField**2 + verticalField**2)

magnitudeImage = cv2.normalize(magnitudeImage, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
directionImage = np.arctan2(verticalField, horizontalField)
directionImage = cv2.normalize(directionImage, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)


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
    

print("Tiles Accepted:", generate.tileContainer.getTileCount())
print("Tiles Rejected:", generate.tilePlacement.overlapRejected)

print("Tiles Attempted:", generate.tileContainer.getTileCount() + 
      generate.tilePlacement.overlapRejected + generate.tilePlacement.boundsRejected)




overlap = False 

for i in range(generate.tileContainer.getTileCount()):
    tile1 = generate.tileContainer.getTile(i)
    
    for j in range(i+1, generate.tileContainer.getTileCount()):
        
        tile2 = generate.tileContainer.getTile(j)
        if (tile1.x < tile2.x + tile2.width and tile1.x
            + tile1.width > tile2.x and tile1.y < tile2.y + tile2.height and 
            tile1.y + tile1.height > tile2.y):
            overlap = True 



imageHeight, imageWidth = generate.sourceImage.shape[:2]

allInsideImage = True 

for i in range(generate.tileContainer.getTileCount()): 
    tile = generate.tileContainer.getTile(i)
    
    if (tile.x < 0 or tile.y < 0 or tile.x + tile.width > imageWidth or 
        tile.y + tile.height >imageHeight):
        allInsideImage = False
  

totalTilePixels =sum(np.count_nonzero(tile.mask >0 )
                      for tile in generate.tilePlacement.tilesPlaced)

actualCoverage = generate.tilePlacement.calculateCoverage()

coveredPixelCount =  round(actualCoverage/100 * imageHeight *imageWidth)

displayMosaic = mosaic.copy()

tileCount = generate.tileContainer.getTileCount()

nominalCoverage = (tileCount*tileSize *tileSize/(imageHeight*imageWidth)) *100



print("Total individual tile pixels:", totalTilePixels)
print("Overlap difference:", totalTilePixels -coveredPixelCount)

print ("Container count:", generate.tileContainer.getTileCount())
print("Placement count:", len(generate.tilePlacement.tilesPlaced))

print("Actual covered area/Nominal coverage:", round(nominalCoverage, 2),"%")



font = cv2.FONT_HERSHEY_SIMPLEX
fontScale = 0.55
fontColor= (0, 0, 0)
thickness = 1

panelHeight = 190
panelWidth = imageWidth
statsPanel = np.full((panelHeight, panelWidth, 3), 255, dtype=np.uint8)

gapSpace = 100-nominalCoverage

cv2.putText(statsPanel, f"Tile Size: {tileSize}x{tileSize}", (20, 40), font, fontScale, 
            fontColor, thickness)

cv2.putText(statsPanel, f"Number of tiles: {tileCount}", (20, 70), font, fontScale, 
            fontColor, thickness)
cv2.putText(statsPanel, f"Nominal Coverage/Covered Area: {nominalCoverage:.2f}%", (20, 100), font, fontScale, 
            fontColor, thickness)
cv2.putText(statsPanel, f"Binary Tile Coverage: {actualCoverage:.2f}%", (20, 130), font, fontScale, 
            fontColor, thickness)

cv2.putText(statsPanel, f"Gap Space: {gapSpace:.2f}%", (20, 160), font, fontScale, 
            fontColor, thickness)


finalDisplay = np.vstack((displayMosaic, statsPanel))


nmsDisplay = cv2.normalize(generate.gradientFlow.nmsMagnitude, None, 0, 255, 
                           cv2.NORM_MINMAX).astype(np.uint8)

outputFolder = "Output"
os.makedirs(outputFolder, exist_ok=True)

cv2.imwrite(os.path.join(outputFolder, "Original_Image.jpg"), generate.sourceImage)
cv2.imwrite(os.path.join(outputFolder, "GVF_Magnitude.jpg"), magnitudeImage)
cv2.imwrite(os.path.join(outputFolder, "GVF_Direction.jpg"), directionImage)
cv2.imwrite(os.path.join(outputFolder, "GVF_Arrows.jpg"), gvfImage)
cv2.imwrite(os.path.join(outputFolder, "Non_Maximum_Suppression.jpg"), nmsDisplay)


cv2.namedWindow("Mosaic Image with Stats", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Mosaic Image with Stats", 1200, 1000)

largeDisplay=cv2.resize(finalDisplay, None, fx=1.5, fy=1.5,
                        interpolation=cv2.INTER_NEAREST)




cv2.imshow("GVF Magnitude", magnitudeImage)
cv2.imshow("GVF Arrows", gvfImage)
cv2.imshow("GVF Direction", directionImage)
cv2.imshow("Non Maximum Suppression", nmsDisplay)


cv2.imwrite(os.path.join(outputFolder, "FinalMosaicImageStats.jpg"), largeDisplay)

cv2.imwrite(os.path.join(outputFolder, "FinalMosaicImage.jpg"),mosaic)
cv2.imshow("Final Mosaic", mosaic)
cv2.imshow("Mosaic Image with Stats", largeDisplay)
cv2.waitKey(0)

cv2.destroyAllWindows()



