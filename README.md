# Amazon KDP Children's Activity Book Generator

Professional-grade Python application for generating print-ready interior pages for Amazon KDP children's activity books.

## 📋 Features

- **6 Activity Types**: Letter Mazes, Number Mazes, Word Search, Dot-to-Dot, Coloring Patterns, Alphabet Adventures
- **KDP-Compliant**: 840x828px at 300 DPI, perfect for Amazon KDP upload
- **Professional Layout**: Precise frame system (719.5x711.6px) with proper margins
- **Three-Zone Design**: Header (title), Content (activity), Footer (page number + author credit)
- **Bulk Generation**: JSON configuration for generating multiple pages at once
- **Print-Safe**: Black and white only, clean typography, child-friendly design
- **PDF Export**: Automatic PNG to PDF conversion with exact dimension preservation
- **Multi-Format Support**: Generate PNG, PDF, or both formats simultaneously
- **PDF Combination**: Optionally combine all pages into one multi-page PDF

## 🎯 Specifications

### Page Dimensions
- **Page Size**: 840 x 828 pixels
- **Resolution**: 300 DPI
- **Frame Size**: 719.5 x 711.6 pixels
- **Frame Position**: 57.2px from left, 57px from top
- **Border**: 2px thin black border with white interior

### Layout Zones
- **Header**: 80px height - Activity title in large, bold font
- **Content**: Main activity area with 30px padding
- **Footer**: 60px height - Page number (left) + Author credit (right)

## 🚀 Quick Start

### Prerequisites

```bash
# Install required packages
pip install -r requirements.txt
```

Or install individually:
```bash
pip install Pillow reportlab PyPDF2
```

### Generate Sample Pages

Run the main script to generate sample pages:

```bash
# Generate PNG files (default)
python kdp_activity_generator.py

# Generate PDF files only
python kdp_activity_generator.py --format pdf

# Generate both PNG and PDF files
python kdp_activity_generator.py --format both

# Generate PDFs and combine into one multi-page PDF
python kdp_activity_generator.py --format pdf --combine-pdf

# Custom output directory
python kdp_activity_generator.py --output my_pages --format both
```

This creates 6 sample activity pages in the `output/` directory (or your specified directory).

### Bulk Generation from Config

Generate multiple pages from a configuration file:

```bash
# Generate PNG files (default)
python bulk_generator.py

# Generate PDF files only
python bulk_generator.py --format pdf

# Generate both PNG and PDF files
python bulk_generator.py --format both

# Generate PDFs and combine into one multi-page PDF
python bulk_generator.py --format pdf --combine-pdf

# Custom config file and output directory
python bulk_generator.py my_config.json my_output_folder --format both

# Full example with all options
python bulk_generator.py config.json output --format pdf --combine-pdf
```

## 📝 Configuration File Format

Create a `config.json` file to define your activity book:

```json
{
  "project_info": {
    "author": "Aymen Mahmudi",
    "book_title": "Children's Activity Book"
  },
  "activities": [
    {
      "type": "letter_maze",
      "letter": "A",
      "page_number": 1
    },
    {
      "type": "number_maze",
      "number": 10,
      "page_number": 2
    },
    {
      "type": "word_search",
      "words": ["CAT", "DOG", "BIRD", "FISH"],
      "title": "Animal Word Search",
      "page_number": 3
    },
    {
      "type": "dot_to_dot",
      "num_dots": 15,
      "shape": "star",
      "page_number": 4
    },
    {
      "type": "coloring_pattern",
      "pattern_type": "geometric",
      "page_number": 5
    },
    {
      "type": "alphabet_adventure",
      "letter": "A",
      "page_number": 6
    }
  ]
}
```

## 🎨 Activity Types

### 1. Letter Maze
Trace the path through a large letter shape.

**Parameters:**
- `letter`: Single letter (A-Z)
- `page_number`: Page number for footer

**Example:**
```json
{
  "type": "letter_maze",
  "letter": "A",
  "page_number": 1
}
```

### 2. Number Maze
Connect numbered dots in sequence.

**Parameters:**
- `number`: Maximum number (e.g., 10 creates dots 1-10)
- `page_number`: Page number for footer

**Example:**
```json
{
  "type": "number_maze",
  "number": 10,
  "page_number": 2
}
```

### 3. Word Search
Find hidden words in a letter grid.

**Parameters:**
- `words`: List of words to find (up to 8 words)
- `title`: Custom title (optional, default: "Word Search")
- `page_number`: Page number for footer

**Example:**
```json
{
  "type": "word_search",
  "words": ["CAT", "DOG", "BIRD", "FISH", "LION"],
  "title": "Animal Word Search",
  "page_number": 3
}
```

### 4. Dot-to-Dot
Connect numbered dots to reveal a picture.

**Parameters:**
- `num_dots`: Number of dots (recommended: 10-20)
- `shape`: Pattern shape ("star" or "circle")
- `page_number`: Page number for footer

**Example:**
```json
{
  "type": "dot_to_dot",
  "num_dots": 15,
  "shape": "star",
  "page_number": 4
}
```

### 5. Coloring Pattern
Geometric patterns for coloring.

**Parameters:**
- `pattern_type`: Pattern style ("geometric", "circles", or "mandala")
- `page_number`: Page number for footer

**Example:**
```json
{
  "type": "coloring_pattern",
  "pattern_type": "circles",
  "page_number": 5
}
```

### 6. Alphabet Adventure
Letter tracing with word examples.

**Parameters:**
- `letter`: Single letter (A-Z)
- `page_number`: Page number for footer

**Example:**
```json
{
  "type": "alphabet_adventure",
  "letter": "A",
  "page_number": 6
}
```

## 💻 Programmatic Usage

You can also use the generators programmatically in your own Python scripts:

```python
from kdp_activity_generator import (
    BasePageGenerator,
    LetterMazeGenerator,
    WordSearchGenerator
)

# Initialize
page_gen = BasePageGenerator()

# Generate a letter maze (PNG only)
letter_maze = LetterMazeGenerator(page_gen)
img = letter_maze.generate(letter='B', page_number=1)
page_gen.save_page(img, "my_letter_maze.png", "my_output", format="png")

# Generate a word search (PDF only)
word_search = WordSearchGenerator(page_gen)
img = word_search.generate(
    words=['HAPPY', 'SMILE', 'LAUGH', 'JOY'],
    title="Emotion Word Search",
    page_number=2
)
page_gen.save_page(img, "my_word_search.png", "my_output", format="pdf")

# Generate both PNG and PDF
img = letter_maze.generate(letter='C', page_number=3)
page_gen.save_page(img, "letter_maze_C.png", "my_output", format="both")

# Combine multiple PDFs
pdf_files = [
    "my_output/my_letter_maze.pdf",
    "my_output/my_word_search.pdf",
    "my_output/letter_maze_C.pdf"
]
page_gen.combine_pdfs(pdf_files, "my_output/combined_book.pdf")
```

## 📁 Project Structure

```
.
├── kdp_activity_generator.py  # Main generator classes
├── bulk_generator.py          # Bulk generation script
├── config.json                # Sample configuration
├── README.md                  # This file
└── output/                    # Generated PNG files (created automatically)
```

## 📄 PDF Generation

### Automatic PNG to PDF Conversion

The generator now supports automatic conversion of PNG files to PDF format, maintaining exact dimensions (840x828 pixels at 300 DPI).

### Output Format Options

- **`--format png`** (default): Generate PNG files only
- **`--format pdf`**: Generate PDF files only (PNG created temporarily then removed)
- **`--format both`**: Generate both PNG and PDF files

### PDF Combination

Use the `--combine-pdf` flag to merge all individual PDF pages into one multi-page PDF file:

```bash
# Generate individual PDFs and combine them
python bulk_generator.py --format pdf --combine-pdf

# Generate both formats and combine PDFs
python kdp_activity_generator.py --format both --combine-pdf
```

### PDF Specifications

- **Dimensions**: 2.8" x 2.76" (840x828 pixels at 300 DPI)
- **Page Size**: 201.6 x 198.72 points
- **Format**: Standard PDF 1.4
- **Compression**: Optimized for print quality
- **Color Space**: RGB (converts to CMYK during KDP processing)

### Workflow Example

```bash
# Complete workflow: Generate config → Create PDFs → Combine
python bulk_generator.py config.json output --format pdf --combine-pdf
```

This creates:
1. Individual PDF files for each page: `page_001_letter_maze.pdf`, `page_002_number_maze.pdf`, etc.
2. Combined multi-page PDF: `Activity_Book_combined.pdf`

## 🎯 Amazon KDP Upload Guidelines

### Option 1: Upload Individual Pages (PNG or PDF)

1. **Generate Your Pages**: Use the bulk generator with your config file
2. **Review Output**: Check all PNG or PDF files in the output directory
3. **Upload to KDP**:
   - Go to Amazon KDP dashboard
   - Create new paperback project
   - Upload interior pages (PNG or PDF files)
   - Verify preview before publishing

### Option 2: Upload Combined PDF (Recommended)

1. **Generate Combined PDF**:
   ```bash
   python bulk_generator.py --format pdf --combine-pdf
   ```
2. **Upload Single File**: Upload the combined PDF to KDP
3. **Verify**: Check the preview in KDP dashboard

### KDP Interior Specifications Met:
- ✅ 300 DPI resolution
- ✅ Correct page dimensions (840x828px / 2.8"x2.76")
- ✅ Black and white only
- ✅ Proper margins and safe zones
- ✅ Professional typography
- ✅ Print-safe design
- ✅ PDF format ready for direct upload

## 🛠️ Customization

### Change Author Name

Edit the `config.json` file:

```json
{
  "project_info": {
    "author": "Your Name Here"
  }
}
```

### Adjust Page Layout

Modify the `PageConfig` class in [`kdp_activity_generator.py`](kdp_activity_generator.py):

```python
class PageConfig:
    PAGE_WIDTH = 840
    PAGE_HEIGHT = 828
    FRAME_WIDTH = 719.5
    FRAME_HEIGHT = 711.6
    # ... adjust other parameters
```

### Add Custom Activity Types

1. Create a new generator class inheriting from `ActivityGenerator`
2. Implement the `generate()` method
3. Register it in `bulk_generator.py`

Example:

```python
class MyCustomGenerator(ActivityGenerator):
    def generate(self, page_number: int = 1) -> Image.Image:
        img, draw = self.page_gen.create_base_page()
        self.page_gen.draw_header(draw, "My Custom Activity")
        
        # Your custom drawing code here
        
        self.page_gen.draw_footer(draw, page_number)
        return img
```

## 📊 Output Quality

All generated images are:
- **High Resolution**: 300 DPI for professional printing
- **Correct Dimensions**: Exact KDP specifications
- **Print-Safe**: Black and white, proper contrast
- **Child-Friendly**: Large fonts, clear layouts, spacious design
- **Publisher-Grade**: Professional appearance suitable for commercial use

## 🐛 Troubleshooting

### Font Issues

If you see font warnings, the system will automatically fall back to available fonts. For best results, ensure these fonts are installed:
- DejaVu Sans
- Liberation Sans
- Arial (Windows)

### Missing Dependencies

```bash
# Install all required packages
pip install -r requirements.txt

# Or install individually
pip install Pillow reportlab PyPDF2
```

### PDF Generation Issues

If PDF generation fails:

1. **Check ReportLab installation**:
   ```bash
   pip install reportlab
   ```

2. **Check PyPDF2 for PDF combination**:
   ```bash
   pip install PyPDF2
   ```

3. **Verify PNG files exist**: PDF conversion requires PNG files to be generated first

### Permission Errors

Ensure you have write permissions in the output directory:

```bash
chmod +w output/
```

### PDF Dimension Verification

To verify PDF dimensions are correct:
- Open PDF in Adobe Acrobat or similar
- Check page size: Should be 2.8" x 2.76" (201.6 x 198.72 points)
- Check resolution: 300 DPI

## 📄 License

This project is provided as-is for creating Amazon KDP activity books. Generated content is yours to publish commercially.

## 👤 Author

Created for generating professional children's activity books for Amazon KDP.

Default author credit: **Aymen Mahmudi** (customizable in config.json)

## 🎉 Ready to Publish!

Your generated PNG or PDF files are ready for immediate upload to Amazon KDP. No additional processing required!

### Quick Start Checklist

1. ✅ Install dependencies: `pip install -r requirements.txt`
2. ✅ Create or edit `config.json` with your activities
3. ✅ Generate files: `python bulk_generator.py --format pdf --combine-pdf`
4. ✅ Review output in the `output/` directory
5. ✅ Upload to Amazon KDP dashboard
6. ✅ Publish your activity book!

### Recommended Workflow for KDP

```bash
# Generate combined PDF for easy upload
python bulk_generator.py config.json output --format pdf --combine-pdf

# This creates:
# - Individual PDF files for each page
# - One combined multi-page PDF ready for KDP upload
```

---

**Happy Publishing! 📚✨**
