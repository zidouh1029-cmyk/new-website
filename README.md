# Amazon KDP Children's Activity Book Generator

Professional-grade Python application for generating print-ready interior pages for Amazon KDP children's activity books.

## 📋 Features

- **6 Activity Types**: Letter Mazes, Number Mazes, Word Search, Dot-to-Dot, Coloring Patterns, Alphabet Adventures
- **KDP-Compliant**: 840x828px at 300 DPI, perfect for Amazon KDP upload
- **Professional Layout**: Precise frame system (719.5x711.6px) with proper margins
- **Three-Zone Design**: Header (title), Content (activity), Footer (page number + author credit)
- **Bulk Generation**: JSON configuration for generating multiple pages at once
- **Print-Safe**: Black and white only, clean typography, child-friendly design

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
pip install Pillow
```

### Generate Sample Pages

Run the main script to generate sample pages:

```bash
python kdp_activity_generator.py
```

This creates 6 sample activity pages in the `output/` directory.

### Bulk Generation from Config

Generate multiple pages from a configuration file:

```bash
python bulk_generator.py
```

Or specify a custom config file and output directory:

```bash
python bulk_generator.py my_config.json my_output_folder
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

# Generate a letter maze
letter_maze = LetterMazeGenerator(page_gen)
img = letter_maze.generate(letter='B', page_number=1)
page_gen.save_page(img, "my_letter_maze.png", "my_output")

# Generate a word search
word_search = WordSearchGenerator(page_gen)
img = word_search.generate(
    words=['HAPPY', 'SMILE', 'LAUGH', 'JOY'],
    title="Emotion Word Search",
    page_number=2
)
page_gen.save_page(img, "my_word_search.png", "my_output")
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

## 🎯 Amazon KDP Upload Guidelines

1. **Generate Your Pages**: Use the bulk generator with your config file
2. **Review Output**: Check all PNG files in the output directory
3. **Upload to KDP**: 
   - Go to Amazon KDP dashboard
   - Create new paperback project
   - Upload interior pages (PNG files)
   - Verify preview before publishing

### KDP Interior Specifications Met:
- ✅ 300 DPI resolution
- ✅ Correct page dimensions (840x828px)
- ✅ Black and white only
- ✅ Proper margins and safe zones
- ✅ Professional typography
- ✅ Print-safe design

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

### Missing Pillow Module

```bash
pip install Pillow
```

### Permission Errors

Ensure you have write permissions in the output directory:

```bash
chmod +w output/
```

## 📄 License

This project is provided as-is for creating Amazon KDP activity books. Generated content is yours to publish commercially.

## 👤 Author

Created for generating professional children's activity books for Amazon KDP.

Default author credit: **Aymen Mahmudi** (customizable in config.json)

## 🎉 Ready to Publish!

Your generated PNG files are ready for immediate upload to Amazon KDP. No additional processing required!

---

**Happy Publishing! 📚✨**
