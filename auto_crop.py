#!/usr/bin/env python3
"""
Auto Crop Script - Automatically crops all images in a specified directory.
Useful for extracting specific information from templated images with the same canvas size.
"""

import os
import argparse
from pathlib import Path
from PIL import Image
import sys

def get_image_files(directory):
    """Get all image files from the specified directory."""
    image_extensions = {'.png', '.jpg', '.jpeg', '.bmp', '.tiff', '.tif', '.gif'}
    image_files = []
    
    for file_path in Path(directory).iterdir():
        if file_path.is_file() and file_path.suffix.lower() in image_extensions:
            image_files.append(file_path)
    
    return sorted(image_files)

def validate_crop_params(x, y, width, height, image_size):
    """Validate crop parameters against image dimensions."""
    img_width, img_height = image_size
    
    if x < 0 or y < 0:
        raise ValueError("Crop coordinates (x, y) must be non-negative")
    
    if width <= 0 or height <= 0:
        raise ValueError("Crop width and height must be positive")
    
    if x + width > img_width:
        raise ValueError(f"Crop area exceeds image width: x({x}) + width({width}) > image_width({img_width})")
    
    if y + height > img_height:
        raise ValueError(f"Crop area exceeds image height: y({y}) + height({height}) > image_height({img_height})")

def crop_image(image_path, crop_area, output_dir):
    """Crop a single image and save it to the output directory."""
    try:
        with Image.open(image_path) as img:
            # Validate crop parameters
            validate_crop_params(
                crop_area[0],
                crop_area[1],
                crop_area[2] - crop_area[0],
                crop_area[3] - crop_area[1],
                img.size,
            )
            
            # Crop the image
            cropped_img = img.crop(crop_area)
            
            # Create output filename
            output_path = output_dir / image_path.name
            
            # Save the cropped image
            cropped_img.save(output_path)
            print(f"Cropped: {image_path.name} -> {output_path.name}")
            
    except Exception as e:
        print(f"Error processing {image_path.name}: {str(e)}")

def main():
    parser = argparse.ArgumentParser(
        description="Automatically crop all images in a directory",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Crop images from coordinates (100, 50) with size 200x150
  python auto_crop.py -i ./images -o ./cropped -x 100 -y 50 -w 200 -H 150
  
  # Use preview mode to see crop area without saving
  python auto_crop.py -i ./images --preview -x 100 -y 50 -w 200 -H 150
        """
    )
    
    parser.add_argument('-i', '--input', required=True,
                       help='Input directory containing images')
    parser.add_argument('-o', '--output', default='cropped_images',
                       help='Output directory for cropped images (default: cropped_images)')
    parser.add_argument('-x', '--x-coord', type=int, required=True,
                       help='X coordinate of crop area (top-left)')
    parser.add_argument('-y', '--y-coord', type=int, required=True,
                       help='Y coordinate of crop area (top-left)')
    parser.add_argument('-w', '--width', type=int, required=True,
                       help='Width of crop area')
    parser.add_argument('-H', '--height', type=int, required=True,
                       help='Height of crop area')
    parser.add_argument('--preview', action='store_true',
                       help='Preview mode: validate parameters without processing images')
    
    args = parser.parse_args()
    
    # Validate input directory
    input_dir = Path(args.input)
    if not input_dir.exists() or not input_dir.is_dir():
        print(f"Error: Input directory '{args.input}' does not exist or is not a directory")
        sys.exit(1)
    
    # Create output directory
    output_dir = Path(args.output)
    output_dir.mkdir(exist_ok=True)
    
    # Get all image files
    image_files = get_image_files(input_dir)
    
    if not image_files:
        print(f"No image files found in '{input_dir}'")
        sys.exit(1)
    
    print(f"Found {len(image_files)} image files in '{input_dir}'")
    
    # Define crop area
    crop_area = (args.x_coord, args.y_coord, args.x_coord + args.width, args.y_coord + args.height)
    
    print(f"Crop area: x={args.x_coord}, y={args.y_coord}, width={args.width}, height={args.height}")
    
    if args.preview:
        print("Preview mode: Validating crop parameters...")
        
        # Validate with first image
        try:
            with Image.open(image_files[0]) as img:
                validate_crop_params(args.x_coord, args.y_coord, args.width, args.height, img.size)
                print(f"Image size: {img.size}")
                print("Crop parameters are valid!")
        except Exception as e:
            print(f"Validation error: {str(e)}")
            sys.exit(1)
    else:
        print(f"Processing images and saving to '{output_dir}'...")
        
        # Process all images
        for image_path in image_files:
            crop_image(image_path, crop_area, output_dir)
        
        print(f"Completed! Cropped {len(image_files)} images.")

if __name__ == "__main__":
    main()
