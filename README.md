# HEIC to JPEG Converter

A simple Python script to convert HEIC/HEIF images to JPEG format with 100% quality.

- Maintains maximum quality (100%)
- Handles alpha channels properly
- Can process single files or entire directories
- Simple command-line interface

## Requirements

- Python 3.x
- Pillow
- pillow-heif

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Convert a single file:

```bash
python heic_to_jpeg.py path/to/image.heic
```

### Convert all HEIC files in a directory:

```bash
python heic_to_jpeg.py path/to/directory/
```

### Convert with custom output directory:

```bash
python heic_to_jpeg.py path/to/image.heic path/to/output/directory/
```
