# Quick Start Guide

## Installation

### Step 1: Install Python
Make sure you have Python 3.7 or higher installed:

```bash
python --version
# or
python3 --version
```

If not installed, download from [python.org](https://www.python.org/downloads/)

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
# or
pip3 install -r requirements.txt
```

## Generate Your First Pages

### Option 1: Generate Sample Pages (Quick Test)

```bash
python kdp_activity_generator.py
```

This will create 6 sample activity pages in the `output/` folder.

### Option 2: Bulk Generation from Config

```bash
python bulk_generator.py
```

This reads `config.json` and generates all configured pages.

### Option 3: Custom Config File

```bash
python bulk_generator.py my_custom_config.json my_output_folder
```

## Verify Your Output

1. Check the `output/` directory
2. Open the PNG files to verify quality
3. Confirm dimensions: 840x828px at 300 DPI
4. Verify all content is within the frame borders

## Upload to Amazon KDP

1. Log into your Amazon KDP account
2. Create a new paperback project
3. Upload your interior pages (PNG files from output folder)
4. Preview and publish!

## Common Issues

### "No module named 'PIL'"
```bash
pip install Pillow
```

### "Permission denied" when creating output folder
```bash
mkdir output
chmod 755 output
```

### Font warnings
The system will automatically use fallback fonts. For best results, install:
- DejaVu Sans (Linux)
- Liberation Sans (Linux)
- Arial (Windows/Mac)

## Next Steps

1. Edit `config.json` to customize your activity book
2. Change the author name in the config
3. Add more activities
4. Generate and review
5. Upload to KDP!

## Need Help?

Check the full [README.md](README.md) for detailed documentation.
