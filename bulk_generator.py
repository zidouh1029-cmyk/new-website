"""
Bulk Activity Page Generator
Generates multiple activity pages from a configuration file
"""

import json
import os
import argparse
from kdp_activity_generator import (
    BasePageGenerator,
    LetterMazeGenerator,
    NumberMazeGenerator,
    WordSearchGenerator,
    DotToDotGenerator,
    ColoringPatternGenerator,
    AlphabetAdventureGenerator
)

try:
    from reportlab.pdfgen import canvas
    from reportlab.lib.utils import ImageReader
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False


class BulkGenerator:
    """Generate multiple activity pages from configuration"""
    
    def __init__(self, config_file: str = "config.json"):
        self.config_file = config_file
        self.page_gen = BasePageGenerator()
        
        # Initialize all generators
        self.generators = {
            'letter_maze': LetterMazeGenerator(self.page_gen),
            'number_maze': NumberMazeGenerator(self.page_gen),
            'word_search': WordSearchGenerator(self.page_gen),
            'dot_to_dot': DotToDotGenerator(self.page_gen),
            'coloring_pattern': ColoringPatternGenerator(self.page_gen),
            'alphabet_adventure': AlphabetAdventureGenerator(self.page_gen)
        }
    
    def load_config(self) -> dict:
        """Load configuration from JSON file"""
        try:
            with open(self.config_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Error: Configuration file '{self.config_file}' not found.")
            return None
        except json.JSONDecodeError as e:
            print(f"Error: Invalid JSON in configuration file: {e}")
            return None
    
    def generate_all(self, output_dir: str = "output", output_format: str = "png"):
        """Generate all pages from configuration
        
        Args:
            output_dir: Directory to save output files
            output_format: Output format - 'png', 'pdf', or 'both'
        """
        config = self.load_config()
        if not config:
            return
        
        # Validate format
        if output_format not in ['png', 'pdf', 'both']:
            print(f"Error: Invalid format '{output_format}'. Use 'png', 'pdf', or 'both'")
            return
        
        # Check reportlab availability for PDF
        if output_format in ['pdf', 'both'] and not REPORTLAB_AVAILABLE:
            print("Error: reportlab is required for PDF generation.")
            print("Install it with: pip install reportlab")
            return
        
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        print("=" * 60)
        print("Amazon KDP Activity Book - Bulk Generator")
        print("=" * 60)
        
        # Get project info
        project_info = config.get('project_info', {})
        author = project_info.get('author', 'Aymen Mahmudi')
        book_title = project_info.get('book_title', 'Activity Book')
        
        print(f"\nBook Title: {book_title}")
        print(f"Author: {author}")
        print(f"Output Directory: {output_dir}")
        print(f"Output Format: {output_format.upper()}")
        print(f"\nGenerating {len(config.get('activities', []))} pages...")
        print("-" * 60)
        
        # Generate each activity
        activities = config.get('activities', [])
        success_count = 0
        generated_images = []
        
        for idx, activity in enumerate(activities, 1):
            activity_type = activity.get('type')
            page_number = activity.get('page_number', idx)
            
            try:
                if activity_type not in self.generators:
                    print(f"⚠ Warning: Unknown activity type '{activity_type}' - skipping")
                    continue
                
                # Generate the page
                img = self._generate_activity(activity_type, activity)
                
                # Save as PNG if requested
                if output_format in ['png', 'both']:
                    filename = f"page_{page_number:03d}_{activity_type}.png"
                    filepath = os.path.join(output_dir, filename)
                    self.page_gen.save_page(img, filename, output_dir)
                
                # Save as individual PDF if requested
                if output_format in ['pdf', 'both']:
                    pdf_filename = f"page_{page_number:03d}_{activity_type}.pdf"
                    pdf_filepath = os.path.join(output_dir, pdf_filename)
                    self._save_as_pdf(img, pdf_filepath)
                    print(f"✓ Generated: {pdf_filename}")
                
                # Store image for combined PDF
                generated_images.append((img, page_number, activity_type))
                success_count += 1
                
            except Exception as e:
                print(f"✗ Error generating {activity_type} (page {page_number}): {e}")
        
        # Generate combined PDF if requested
        if output_format in ['pdf', 'both'] and generated_images:
            combined_pdf = os.path.join(output_dir, f"{book_title.replace(' ', '_')}_Complete.pdf")
            self._create_combined_pdf(generated_images, combined_pdf, book_title, author)
            print(f"\n✓ Combined PDF created: {os.path.basename(combined_pdf)}")
        
        print("-" * 60)
        print(f"\n✓ Successfully generated {success_count}/{len(activities)} pages")
        print(f"✓ Files saved to: {output_dir}/")
        
        if output_format in ['png', 'both']:
            print(f"  - {success_count} PNG files")
        if output_format in ['pdf', 'both']:
            print(f"  - {success_count} individual PDF files")
            print(f"  - 1 combined multi-page PDF")
        
        print("\n" + "=" * 60)
        print("Ready for Amazon KDP upload!")
        print("=" * 60)
    
    def _generate_activity(self, activity_type: str, params: dict):
        """Generate a single activity page"""
        generator = self.generators[activity_type]
        
        # Remove type and extract parameters
        gen_params = {k: v for k, v in params.items() if k != 'type'}
        
        # Generate based on type
        if activity_type == 'letter_maze':
            return generator.generate(
                letter=gen_params.get('letter', 'A'),
                page_number=gen_params.get('page_number', 1)
            )
        
        elif activity_type == 'number_maze':
            return generator.generate(
                number=gen_params.get('number', 10),
                page_number=gen_params.get('page_number', 1)
            )
        
        elif activity_type == 'word_search':
            return generator.generate(
                words=gen_params.get('words', ['WORD']),
                page_number=gen_params.get('page_number', 1),
                title=gen_params.get('title', 'Word Search')
            )
        
        elif activity_type == 'dot_to_dot':
            return generator.generate(
                num_dots=gen_params.get('num_dots', 10),
                page_number=gen_params.get('page_number', 1),
                shape=gen_params.get('shape', 'circle')
            )
        
        elif activity_type == 'coloring_pattern':
            return generator.generate(
                pattern_type=gen_params.get('pattern_type', 'geometric'),
                page_number=gen_params.get('page_number', 1)
            )
        
        elif activity_type == 'alphabet_adventure':
            return generator.generate(
                letter=gen_params.get('letter', 'A'),
                page_number=gen_params.get('page_number', 1)
            )
        
        else:
            raise ValueError(f"Unknown activity type: {activity_type}")
    
    def _save_as_pdf(self, img, filepath: str):
        """Save a single image as PDF"""
        # Convert PIL image to PDF
        c = canvas.Canvas(filepath, pagesize=(img.width, img.height))
        
        # Draw image
        img_reader = ImageReader(img)
        c.drawImage(img_reader, 0, 0, width=img.width, height=img.height)
        
        c.save()
    
    def _create_combined_pdf(self, images, filepath: str, title: str, author: str):
        """Create a combined multi-page PDF from all images"""
        if not images:
            return
        
        # Get dimensions from first image
        first_img = images[0][0]
        page_width = first_img.width
        page_height = first_img.height
        
        # Create PDF
        c = canvas.Canvas(filepath, pagesize=(page_width, page_height))
        
        # Set metadata
        c.setTitle(title)
        c.setAuthor(author)
        c.setSubject(f"{title} - Children's Activity Book")
        c.setCreator("KDP Activity Book Generator")
        
        # Add each page
        for img, page_num, activity_type in images:
            img_reader = ImageReader(img)
            c.drawImage(img_reader, 0, 0, width=page_width, height=page_height)
            c.showPage()
        
        c.save()


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='Generate children\'s activity book pages for Amazon KDP'
    )
    parser.add_argument(
        '--config',
        default='config.json',
        help='Path to configuration JSON file (default: config.json)'
    )
    parser.add_argument(
        '--output',
        default='output',
        help='Output directory for generated files (default: output)'
    )
    parser.add_argument(
        '--format',
        choices=['png', 'pdf', 'both'],
        default='png',
        help='Output format: png, pdf, or both (default: png)'
    )
    
    args = parser.parse_args()
    
    # Generate all pages
    generator = BulkGenerator(args.config)
    generator.generate_all(args.output, args.format)


if __name__ == "__main__":
    main()
