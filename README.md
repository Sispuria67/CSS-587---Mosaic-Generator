# Artificial Mosaic Generation Using Gradient Vector Flow

## Project Overview

This project implements an artificial mosaic generation technique based on the research paper **"A Novel Artificial Mosaic Generation Technique Driven by Local Gradient Analysis"** by Battiato et al. (2008).

The goal is to generate a mosaic representation of an input image using small, non-overlapping rectangular tiles. Tile placement and orientation are guided by image gradients and Gradient Vector Flow (GVF), helping preserve important image edges and structures.

The implementation uses Python, OpenCV, and NumPy.

## Algorithm Overview

The mosaic generation process consists of the following stages:

1. **Image Preprocessing**
   - Load the input image.
   - Convert the image to grayscale.
   - Apply histogram equalization.
   - Calculate image gradients using the Roberts Cross operator.

2. **Gradient Vector Flow**
   - Calculate the Gradient Vector Flow field from the image gradients.
   - Use the GVF field to determine tile orientations.
   - Calculate gradient magnitude and direction.

3. **Edge-Based Tile Placement**
   - Apply non-maximum suppression to identify local gradient maxima.
   - Use strong and weak edge thresholds to identify important image structures.
   - Sort strong edge locations by gradient magnitude.
   - Place tiles along strong edges and trace connected weak-edge locations.
   - Reject placements that overlap existing tiles or fall outside the image boundaries.

4. **Raster-Based Tile Placement**
   - Scan the image from left to right and top to bottom.
   - Attempt to place additional tiles in available areas.
   - Use the local GVF field to determine tile orientation.
   - Reject overlapping or out-of-bounds placements.

5. **Mosaic Rendering**
   - Combine the accepted tiles into the final mosaic.
   - Display unoccupied areas using a gray background to make the gaps visible.

## Project Structure

The project is organized into the following Python files:

| File | Description |
|---|---|
| `GradientVectorFlow.py` | Calculates image gradients and the Gradient Vector Flow field. |
| `Tile.py` | Represents an individual tile, including its position, dimensions, orientation, and mask. |
| `TileContainer.py` | Stores and manages accepted tiles. |
| `TilePlacement.py` | Handles tile orientation, placement, boundary checks, and overlap detection. |
| `MosaicRender.py` | Renders the accepted tiles into the final mosaic image. |
| `MosaicGenerator.py` | Coordinates preprocessing, edge-based placement, raster filling, and rendering. |
<<<<<<< HEAD
| `Main.py` | Runs the mosaic generator and displays and saves the results. |
=======
| `test.py` | Runs the mosaic generator and displays and saves the results. |
>>>>>>> dd88fc07c45bc77ad62b2ec3ce5690fc9c5665fe

## Requirements

The project requires Python and the following libraries:

- Python 3
- OpenCV (`opencv-python`)
- NumPy

Install the required libraries using:

```bash
pip install opencv-python numpy
```

## Input Image

The input image is loaded from:

```text
<<<<<<< HEAD
Assets/Images/Lena.jpg
=======
Assets/Images/Palermo.jpg
>>>>>>> dd88fc07c45bc77ad62b2ec3ce5690fc9c5665fe
```

Make sure the image exists at this location before running the program.

The implementation uses the input image at its original resolution.

## Running the Project

1. Make sure Python and the required libraries are installed.
<<<<<<< HEAD
2. Verify that the input image is located in `Assets/Images/Lena.jpg`.
=======
2. Verify that the input image is located in `Assets/Images/Palermo.jpg`.
>>>>>>> dd88fc07c45bc77ad62b2ec3ce5690fc9c5665fe
3. Open a terminal in the project directory.
4. Run:

```bash
python test.py
```

The program generates the mosaic and displays the output images and visualizations.

## Changing Tile Size

The default tile size is **5×5 pixels**.

To change the tile size, open `test.py` and modify the `tileSize` variable:

```python
tileSize = 5
```

For example:

| Setting | Tile Dimensions |
|---|---|
| `tileSize = 3` | 3×3 pixels |
| `tileSize = 5` | 5×5 pixels |
| `tileSize = 6` | 6×6 pixels |
| `tileSize = 10` | 10×10 pixels |
| `tileSize = 14` | 14×14 pixels |

The implementation currently supports square tiles. Rectangular tile dimensions, such as the 3×9 example shown in the reference paper, are not currently supported.

## Output

The program saves generated images in the `Output` directory, including:

- Original input image
- GVF magnitude visualization
- GVF direction visualization
- GVF vector field visualization
- Non-maximum suppression visualization
- Final mosaic image
- Final mosaic image with statistics

The statistics include tile size, accepted tile count, nominal coverage, actual tile coverage, and gap space.

## Implementation Results

For the 667×667 Lena comparison image using 5×5 tiles, the implementation produced the following results:

| Measurement | Result |
|---|---:|
| Accepted tiles | 13,749 |
| Edge-stage tiles | 1,369 |
| Raster-stage tiles | 12,380 |
| Nominal coverage | 77.26% |
| Actual binary-mask coverage | 71.01% |
| Actual gap space | 28.99% |
| Overlapping occupied pixels | 0 |

The reference paper reports 13,412 tiles and 75.4% nominal coverage for its Lena example. The results are comparable, although the implementation is not an exact reproduction of the original algorithm.

## Reference

Battiato, S., Farinella, G. M., & Gallo, G. (2008). *A Novel Artificial Mosaic Generation Technique Driven by Local Gradient Analysis.*

