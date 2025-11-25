#!/usr/bin/env python3

import os
import sys
import glob
from PIL import Image
import pillow_heif

def convert_heic_to_jpeg(input_path, output_dir=None):
    """
    Convert HEIC image to JPEG with 100% quality. Uses Pillow image manipulation 
    library. 
    Author: almartin

    Args:
        input_path: Path to HEIC file or directory containing HEIC files
        output_dir: Optional output directory for converted images
    """
    
    pillow_heif.register_heif_opener()

    # Process file or directory
    if os.path.isfile(input_path):
        if input_path.lower().endswith(('.heic', '.heif')):
            process_file(input_path, output_dir)
    elif os.path.isdir(input_path):
        # Find all HEIC/HEIF files (case-insensitive)
        heic_files = (glob.glob(os.path.join(input_path, '*.heic')) +
                     glob.glob(os.path.join(input_path, '*.HEIC')))
        heif_files = (glob.glob(os.path.join(input_path, '*.heif')) +
                     glob.glob(os.path.join(input_path, '*.HEIF')))

        all_files = heic_files + heif_files

        if not all_files:
            print(f"No HEIC/HEIF files found in {input_path}")
            return

        for file_path in all_files:
            process_file(file_path, output_dir)
    else:
        print(f"Error: {input_path} is not a valid file or directory")

def process_file(file_path, output_dir=None):
    """Process a single HEIC/HEIF file."""
    try:
        # Get output directory
        base_dir = output_dir if output_dir else os.path.dirname(file_path)

        # Get filename without extension
        filename = os.path.basename(file_path)
        name, _ = os.path.splitext(filename)

        # Create output path
        output_path = os.path.join(base_dir, f"{name}.jpg")

        # Open the HEIC image
        img = Image.open(file_path)

        # Convert and save as JPEG with 100% quality
        if img.mode in ("RGBA", "LA"):
            # JPEG doesn't support alpha channel, convert to RGB
            background = Image.new("RGB", img.size, (255, 255, 255))
            background.paste(img, mask=img.split()[3])  # 3 is the alpha channel
            background.save(output_path, "JPEG", quality=100)
        else:
            img.save(output_path, "JPEG", quality=100)

        print(f"Converted: {file_path} -> {output_path}")

    except Exception as e:
        print(f"Error converting {file_path}: {e}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python heic_to_jpeg.py <path_to_heic_file_or_folder> [output_directory]")
        sys.exit(1)

    input_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else None

    # Create output directory if specified and doesn't exist
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)

    convert_heic_to_jpeg(input_path, output_dir)

if __name__ == "__main__":
    main()
