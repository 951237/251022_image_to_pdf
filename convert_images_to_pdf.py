#!/usr/bin/env python3
"""
Image to PDF Converter
Converts all images in the 'imgs' folder to a single PDF file in the 'result' folder.
"""

import os
import sys
from datetime import datetime
from pathlib import Path
from PIL import Image

# Supported image formats
SUPPORTED_FORMATS = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.tif'}

def get_image_files(imgs_folder):
    """
    Scan the imgs folder and return a sorted list of image files.
    
    Args:
        imgs_folder: Path to the folder containing images
        
    Returns:
        List of Path objects for valid image files, sorted by filename
    """
    imgs_path = Path(imgs_folder)
    
    if not imgs_path.exists():
        print(f"Error: The folder '{imgs_folder}' does not exist.")
        sys.exit(1)
    
    if not os.access(imgs_path, os.R_OK):
        print(f"Error: No read permission for folder '{imgs_folder}'.")
        sys.exit(1)
    
    # Get all files with supported image extensions
    image_files = []
    for file_path in imgs_path.iterdir():
        if file_path.is_file() and file_path.suffix.lower() in SUPPORTED_FORMATS:
            image_files.append(file_path)
    
    # Sort by filename (alphanumeric order)
    image_files.sort(key=lambda x: x.name.lower())
    
    return image_files

def convert_images_to_pdf(image_files, output_path):
    """
    Convert a list of image files to a single PDF.
    
    Args:
        image_files: List of Path objects for image files
        output_path: Path where the PDF should be saved
    """
    if not image_files:
        print("Error: No image files found in the 'imgs' folder.")
        sys.exit(1)
    
    print(f"Found {len(image_files)} image(s) to convert.")
    
    # Convert images to RGB mode and collect them
    images_to_save = []
    skipped_files = []
    
    for img_path in image_files:
        try:
            print(f"Processing: {img_path.name}")
            img = Image.open(img_path)
            
            # Convert to RGB if necessary (PDF requires RGB mode)
            if img.mode in ('RGBA', 'LA', 'P'):
                # Create white background for transparency
                rgb_img = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                rgb_img.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
                img = rgb_img
            elif img.mode != 'RGB':
                img = img.convert('RGB')
            
            images_to_save.append(img)
            
        except Exception as e:
            print(f"Warning: Failed to process '{img_path.name}': {e}")
            skipped_files.append(img_path.name)
    
    if not images_to_save:
        print("Error: No valid images could be processed.")
        sys.exit(1)
    
    # Save as PDF
    try:
        print(f"\nCreating PDF: {output_path}")
        first_image = images_to_save[0]
        remaining_images = images_to_save[1:]
        
        first_image.save(
            output_path,
            save_all=True,
            append_images=remaining_images,
            resolution=100.0,
            quality=95,
            optimize=False
        )
        
        print(f"✓ Successfully created PDF: {output_path}")
        print(f"  - Total pages: {len(images_to_save)}")
        
        if skipped_files:
            print(f"\nSkipped {len(skipped_files)} file(s) due to errors:")
            for filename in skipped_files:
                print(f"  - {filename}")
                
    except Exception as e:
        print(f"Error: Failed to create PDF: {e}")
        sys.exit(1)

def main():
    """Main function to orchestrate the image to PDF conversion."""
    
    # Get script directory
    script_dir = Path(__file__).parent
    imgs_folder = script_dir / 'imgs'
    result_folder = script_dir / 'result'
    
    print("=" * 60)
    print("Image to PDF Converter")
    print("=" * 60)
    
    # Create result folder if it doesn't exist
    try:
        result_folder.mkdir(exist_ok=True)
        if not os.access(result_folder, os.W_OK):
            print(f"Error: No write permission for folder '{result_folder}'.")
            sys.exit(1)
    except Exception as e:
        print(f"Error: Failed to create result folder: {e}")
        sys.exit(1)
    
    # Get image files
    image_files = get_image_files(imgs_folder)
    
    if not image_files:
        print("Error: No image files found in the 'imgs' folder.")
        print(f"Supported formats: {', '.join(sorted(SUPPORTED_FORMATS))}")
        sys.exit(1)
    
    # Generate output filename based on current date
    current_date = datetime.now().strftime('%y%m%d')
    output_filename = f"{current_date}_result.pdf"
    output_path = result_folder / output_filename
    
    # Convert images to PDF
    convert_images_to_pdf(image_files, output_path)
    
    print("\n" + "=" * 60)
    print("Conversion completed successfully!")
    print("=" * 60)

if __name__ == '__main__':
    main()
