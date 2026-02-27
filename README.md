# Auto Crop Script

A Python script that automatically crops all images in a specified directory, assuming all files have the same canvas size. This is particularly useful for extracting specific information from templated images (like screenshots, forms, or standardized documents).

## Features

- Supports multiple image formats: PNG, JPG, JPEG, BMP, TIFF, GIF
- Batch processing of all images in a directory
- Crop parameter validation
- Preview mode to test crop coordinates
- Custom output directory
- Error handling and progress feedback

## Requirements

- Python 3.6+
- Pillow (PIL) library

Install the required package:
```bash
pip install Pillow
```

## Usage

### Basic Usage

```bash
python auto_crop.py -i INPUT_DIR -o OUTPUT_DIR -x X_COORD -y Y_COORD -w WIDTH -H HEIGHT
```

### Parameters

- `-i, --input`: Input directory containing images (required)
- `-o, --output`: Output directory for cropped images (default: cropped_images)
- `-x, --x-coord`: X coordinate of crop area (top-left corner) (required)
- `-y, --y-coord`: Y coordinate of crop area (top-left corner) (required)
- `-w, --width`: Width of crop area (required)
- `-H, --height`: Height of crop area (required)
- `--preview`: Preview mode to validate parameters without processing images

### Examples

#### Crop images from coordinates (100, 50) with size 200x150:
```bash
python auto_crop.py -i ./images -o ./cropped -x 100 -y 50 -w 200 -H 150
```

#### Preview mode to test crop coordinates:
```bash
python auto_crop.py -i ./images --preview -x 100 -y 50 -w 200 -H 150
```

#### Process screenshots to extract a specific region:
```bash
python auto_crop.py -i ./screenshots -x 50 -y 100 -w 400 -H 300
```

## How to Find Crop Coordinates

1. Open one of your template images in an image editor
2. Use the selection tool to identify the area you want to crop
3. Note the coordinates and dimensions:
   - X: horizontal position from left edge
   - Y: vertical position from top edge
   - Width: horizontal size of selection
   - Height: vertical size of selection

4. Use preview mode to validate your coordinates before processing all images

## Example Workflow

Let's say you have screenshots of a dashboard and want to extract only the chart area:

1. **Find coordinates**: Open one screenshot, select the chart area, note it's at (200, 150) with size 600x400
2. **Preview**: `python auto_crop.py -i ./screenshots --preview -x 200 -y 150 -w 600 -H 400`
3. **Process**: `python auto_crop.py -i ./screenshots -o ./charts -x 200 -y 150 -w 600 -H 400`

## Error Handling

The script includes validation for:
- Non-existent input directories
- Invalid crop coordinates (negative values or areas outside image bounds)
- Unsupported file formats
- Missing images in input directory

## Output

The script will:
- Create the output directory if it doesn't exist
- Process all supported images in the input directory
- Save cropped images with the same filenames in the output directory
- Provide progress feedback and error messages
