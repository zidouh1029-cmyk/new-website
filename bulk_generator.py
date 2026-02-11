"""
Bulk Activity Page Generator
Generates multiple activity pages from a configuration file
Supports PNG, PDF, or both formats with optional PDF combination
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


class BulkGenerator:
    """Generate multiple activity pages from configuration"""
    
    def __init__(self, config_file: str = "config.json", output_format: str = "png",
                 combine_pdf: bool = False):
        self.config_file = config_file
        self.output_format = output_format
        self.combine_pdf = combine_pdf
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
    
    def generate_all(self, output_dir: str = "output"):
        """Generate all pages from configuration"""
        config = self.load_config()
        if not config:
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
        print(f"Output Format: {self.output_format.upper()}")
        if self.combine_pdf:
            print("PDF Combination: Enabled")
        print(f"\nGenerating {len(config.get('activities', []))} pages...")
        print("-" * 60)
        
        # Generate each activity
        activities = config.get('activities', [])
        success_count = 0
        pdf_files = []  # Track PDF files for combination
        
        for idx, activity in enumerate(activities, 1):
            activity_type = activity.get('type')
            page_number = activity.get('page_number', idx)
            
            try:
                if activity_type not in self.generators:
                    print(f"⚠ Warning: Unknown activity type '{activity_type}' - skipping")
                    continue
                
                # Generate the page
                img = self._generate_activity(activity_type, activity)
                
                # Save the page
                filename = f"page_{page_number:03d}_{activity_type}.png"
                self.page_gen.save_page(img, filename, output_dir, self.output_format)
                success_count += 1
                
                # Track PDF files for combination
                if self.output_format in ['pdf', 'both']:
                    pdf_filename = filename.replace('.png', '.pdf')
                    pdf_files.append(os.path.join(output_dir, pdf_filename))
                
            except Exception as e:
                print(f"✗ Error generating {activity_type} (page {page_number}): {e}")
        
        # Combine PDFs if requested
        if self.combine_pdf and pdf_files:
            print("-" * 60)
            combined_path = os.path.join(output_dir, f"{book_title.replace(' ', '_')}_combined.pdf")
            self.page_gen.combine_pdfs(pdf_files, combined_path)
        
        print("-" * 60)
        print(f"\n✓ Successfully generated {success_count}/{len(activities)} pages")
        print(f"✓ Files saved to: {output_dir}/")
        if self.combine_pdf and pdf_files:
            print(f"✓ Combined PDF: {combined_path}")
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


def main():
    """Main entry point"""
    # Parse command-line arguments
    parser = argparse.ArgumentParser(
        description='Bulk Activity Page Generator - Generate multiple pages from config',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python bulk_generator.py                                    # Generate PNG files (default)
  python bulk_generator.py --format pdf                       # Generate PDF files only
  python bulk_generator.py --format both                      # Generate both PNG and PDF
  python bulk_generator.py --format pdf --combine-pdf         # Generate PDFs and combine them
  python bulk_generator.py config.json output --format both   # Custom config and output dir
        """
    )
    
    parser.add_argument(
        'config_file',
        nargs='?',
        default='config.json',
        help='Configuration JSON file (default: config.json)'
    )
    
    parser.add_argument(
        'output_dir',
        nargs='?',
        default='output',
        help='Output directory (default: output)'
    )
    
    parser.add_argument(
        '--format',
        choices=['png', 'pdf', 'both'],
        default='png',
        help='Output format: png (default), pdf, or both'
    )
    
    parser.add_argument(
        '--combine-pdf',
        action='store_true',
        help='Combine all PDFs into one multi-page PDF (requires --format pdf or both)'
    )
    
    args = parser.parse_args()
    
    # Generate all pages
    generator = BulkGenerator(args.config_file, args.format, args.combine_pdf)
    generator.generate_all(args.output_dir)


if __name__ == "__main__":
    main()
