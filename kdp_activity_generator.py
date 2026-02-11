"""
Amazon KDP Children's Activity Book Interior Page Generator
Professional-grade PNG generator for print-ready activity pages
"""

from PIL import Image, ImageDraw, ImageFont
import os
from typing import Tuple, Optional
from abc import ABC, abstractmethod


class PageConfig:
    """Configuration for KDP page specifications"""
    # Page dimensions
    PAGE_WIDTH = 840  # pixels
    PAGE_HEIGHT = 828  # pixels
    DPI = 300
    
    # Frame specifications
    FRAME_WIDTH = 719.5
    FRAME_HEIGHT = 711.6
    FRAME_LEFT = 57.2
    FRAME_TOP = 57
    
    # Border
    BORDER_WIDTH = 2
    
    # Colors
    COLOR_BLACK = (0, 0, 0)
    COLOR_WHITE = (255, 255, 255)
    
    # Layout zones (relative to frame)
    HEADER_HEIGHT = 80
    FOOTER_HEIGHT = 60
    CONTENT_PADDING = 30


class BasePageGenerator:
    """Base class for generating activity pages"""
    
    def __init__(self, config: PageConfig = None):
        self.config = config or PageConfig()
        
    def create_base_page(self) -> Tuple[Image.Image, ImageDraw.Draw]:
        """Create base page with frame and borders"""
        # Create white background
        img = Image.new('RGB', 
                       (self.config.PAGE_WIDTH, self.config.PAGE_HEIGHT), 
                       self.config.COLOR_WHITE)
        draw = ImageDraw.Draw(img)
        
        # Draw frame border
        frame_coords = [
            self.config.FRAME_LEFT,
            self.config.FRAME_TOP,
            self.config.FRAME_LEFT + self.config.FRAME_WIDTH,
            self.config.FRAME_TOP + self.config.FRAME_HEIGHT
        ]
        
        # Draw thin black border
        draw.rectangle(frame_coords, 
                      outline=self.config.COLOR_BLACK, 
                      width=self.config.BORDER_WIDTH)
        
        return img, draw
    
    def get_font(self, size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
        """Get font with fallback options"""
        font_options = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
            "arial.ttf",
            "Arial.ttf"
        ]
        
        for font_path in font_options:
            try:
                return ImageFont.truetype(font_path, size)
            except:
                continue
        
        # Fallback to default
        return ImageFont.load_default()
    
    def draw_header(self, draw: ImageDraw.Draw, title: str):
        """Draw header with activity title"""
        font = self.get_font(36, bold=True)
        
        # Calculate text position (centered in header zone)
        bbox = draw.textbbox((0, 0), title, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        x = self.config.FRAME_LEFT + (self.config.FRAME_WIDTH - text_width) / 2
        y = self.config.FRAME_TOP + 20
        
        draw.text((x, y), title, fill=self.config.COLOR_BLACK, font=font)
    
    def draw_footer(self, draw: ImageDraw.Draw, page_number: int, author: str = "Aymen Mahmudi"):
        """Draw footer with page number and author credit"""
        font = self.get_font(20)
        
        footer_y = self.config.FRAME_TOP + self.config.FRAME_HEIGHT - 40
        
        # Page number (left)
        page_text = f"Page {page_number}"
        draw.text((self.config.FRAME_LEFT + 20, footer_y), 
                 page_text, fill=self.config.COLOR_BLACK, font=font)
        
        # Author credit (right)
        bbox = draw.textbbox((0, 0), author, font=font)
        text_width = bbox[2] - bbox[0]
        x = self.config.FRAME_LEFT + self.config.FRAME_WIDTH - text_width - 20
        draw.text((x, footer_y), author, fill=self.config.COLOR_BLACK, font=font)
    
    def get_content_area(self) -> Tuple[float, float, float, float]:
        """Get content area coordinates (left, top, right, bottom)"""
        left = self.config.FRAME_LEFT + self.config.CONTENT_PADDING
        top = self.config.FRAME_TOP + self.config.HEADER_HEIGHT
        right = self.config.FRAME_LEFT + self.config.FRAME_WIDTH - self.config.CONTENT_PADDING
        bottom = self.config.FRAME_TOP + self.config.FRAME_HEIGHT - self.config.FOOTER_HEIGHT
        
        return (left, top, right, bottom)
    
    def save_page(self, img: Image.Image, filename: str, output_dir: str = "output"):
        """Save page as PNG with proper DPI"""
        os.makedirs(output_dir, exist_ok=True)
        filepath = os.path.join(output_dir, filename)
        img.save(filepath, "PNG", dpi=(self.config.DPI, self.config.DPI))
        print(f"✓ Generated: {filepath}")


class ActivityGenerator(ABC):
    """Abstract base class for activity generators"""
    
    def __init__(self, page_gen: BasePageGenerator = None):
        self.page_gen = page_gen or BasePageGenerator()
    
    @abstractmethod
    def generate(self, **kwargs) -> Image.Image:
        """Generate activity page"""
        pass


class LetterMazeGenerator(ActivityGenerator):
    """Generate letter maze activities"""
    
    def generate(self, letter: str, page_number: int = 1) -> Image.Image:
        """Generate a letter maze page"""
        img, draw = self.page_gen.create_base_page()
        
        # Draw header
        self.page_gen.draw_header(draw, f"Letter {letter.upper()} Maze")
        
        # Get content area
        left, top, right, bottom = self.page_gen.get_content_area()
        content_width = right - left
        content_height = bottom - top
        
        # Draw large letter in center
        font = self.page_gen.get_font(180, bold=True)
        bbox = draw.textbbox((0, 0), letter.upper(), font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        letter_x = left + (content_width - text_width) / 2
        letter_y = top + (content_height - text_height) / 2 - 50
        
        # Draw letter outline (hollow)
        draw.text((letter_x, letter_y), letter.upper(), 
                 fill=self.page_gen.config.COLOR_WHITE, font=font)
        draw.text((letter_x-2, letter_y-2), letter.upper(), 
                 fill=self.page_gen.config.COLOR_BLACK, font=font)
        draw.text((letter_x, letter_y), letter.upper(), 
                 fill=self.page_gen.config.COLOR_WHITE, font=font)
        
        # Draw maze path (simple zigzag pattern)
        maze_font = self.page_gen.get_font(24)
        instruction = f"Trace the path from START to FINISH!"
        bbox = draw.textbbox((0, 0), instruction, font=maze_font)
        inst_width = bbox[2] - bbox[0]
        draw.text((left + (content_width - inst_width) / 2, top + 10), 
                 instruction, fill=self.page_gen.config.COLOR_BLACK, font=maze_font)
        
        # Draw START and FINISH markers
        marker_font = self.page_gen.get_font(20, bold=True)
        draw.text((left + 20, letter_y - 30), "START", 
                 fill=self.page_gen.config.COLOR_BLACK, font=marker_font)
        draw.text((right - 80, letter_y + text_height + 10), "FINISH", 
                 fill=self.page_gen.config.COLOR_BLACK, font=marker_font)
        
        # Draw simple maze path
        path_points = [
            (left + 50, letter_y),
            (left + 100, letter_y - 40),
            (left + 150, letter_y + 20),
            (letter_x - 20, letter_y + 40),
        ]
        
        for i in range(len(path_points) - 1):
            draw.line([path_points[i], path_points[i+1]], 
                     fill=self.page_gen.config.COLOR_BLACK, width=3)
        
        # Draw footer
        self.page_gen.draw_footer(draw, page_number)
        
        return img


class NumberMazeGenerator(ActivityGenerator):
    """Generate number maze activities"""
    
    def generate(self, number: int, page_number: int = 1) -> Image.Image:
        """Generate a number maze page"""
        img, draw = self.page_gen.create_base_page()
        
        # Draw header
        self.page_gen.draw_header(draw, f"Number {number} Maze")
        
        # Get content area
        left, top, right, bottom = self.page_gen.get_content_area()
        content_width = right - left
        content_height = bottom - top
        
        # Draw instruction
        inst_font = self.page_gen.get_font(24)
        instruction = f"Connect the dots from 1 to {number}!"
        bbox = draw.textbbox((0, 0), instruction, font=inst_font)
        inst_width = bbox[2] - bbox[0]
        draw.text((left + (content_width - inst_width) / 2, top + 10), 
                 instruction, fill=self.page_gen.config.COLOR_BLACK, font=inst_font)
        
        # Draw numbered circles in a pattern
        num_font = self.page_gen.get_font(28, bold=True)
        circle_radius = 25
        
        # Create a simple circular pattern
        import math
        center_x = left + content_width / 2
        center_y = top + content_height / 2 + 20
        pattern_radius = min(content_width, content_height) / 3
        
        for i in range(1, number + 1):
            angle = (i - 1) * (2 * math.pi / number) - math.pi / 2
            x = center_x + pattern_radius * math.cos(angle)
            y = center_y + pattern_radius * math.sin(angle)
            
            # Draw circle
            draw.ellipse([x - circle_radius, y - circle_radius,
                         x + circle_radius, y + circle_radius],
                        outline=self.page_gen.config.COLOR_BLACK, width=2)
            
            # Draw number
            num_text = str(i)
            bbox = draw.textbbox((0, 0), num_text, font=num_font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            draw.text((x - text_width / 2, y - text_height / 2), 
                     num_text, fill=self.page_gen.config.COLOR_BLACK, font=num_font)
        
        # Draw footer
        self.page_gen.draw_footer(draw, page_number)
        
        return img


class WordSearchGenerator(ActivityGenerator):
    """Generate word search puzzles"""
    
    def generate(self, words: list, page_number: int = 1, title: str = "Word Search") -> Image.Image:
        """Generate a word search page"""
        img, draw = self.page_gen.create_base_page()
        
        # Draw header
        self.page_gen.draw_header(draw, title)
        
        # Get content area
        left, top, right, bottom = self.page_gen.get_content_area()
        content_width = right - left
        content_height = bottom - top
        
        # Draw instruction
        inst_font = self.page_gen.get_font(20)
        instruction = "Find the words hidden in the grid!"
        bbox = draw.textbbox((0, 0), instruction, font=inst_font)
        inst_width = bbox[2] - bbox[0]
        draw.text((left + (content_width - inst_width) / 2, top + 5), 
                 instruction, fill=self.page_gen.config.COLOR_BLACK, font=inst_font)
        
        # Draw grid
        grid_size = 10
        cell_size = min((content_width - 150) / grid_size, (content_height - 150) / grid_size)
        grid_width = cell_size * grid_size
        grid_height = cell_size * grid_size
        
        grid_left = left + (content_width - grid_width - 120) / 2
        grid_top = top + 40
        
        # Draw grid lines
        grid_font = self.page_gen.get_font(int(cell_size * 0.5))
        
        for i in range(grid_size + 1):
            # Vertical lines
            x = grid_left + i * cell_size
            draw.line([(x, grid_top), (x, grid_top + grid_height)], 
                     fill=self.page_gen.config.COLOR_BLACK, width=1)
            # Horizontal lines
            y = grid_top + i * cell_size
            draw.line([(grid_left, y), (grid_left + grid_width, y)], 
                     fill=self.page_gen.config.COLOR_BLACK, width=1)
        
        # Fill grid with random letters
        import random
        for row in range(grid_size):
            for col in range(grid_size):
                letter = random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
                x = grid_left + col * cell_size + cell_size / 2
                y = grid_top + row * cell_size + cell_size / 2
                
                bbox = draw.textbbox((0, 0), letter, font=grid_font)
                text_width = bbox[2] - bbox[0]
                text_height = bbox[3] - bbox[1]
                
                draw.text((x - text_width / 2, y - text_height / 2), 
                         letter, fill=self.page_gen.config.COLOR_BLACK, font=grid_font)
        
        # Draw word list
        word_font = self.page_gen.get_font(18)
        word_list_x = grid_left + grid_width + 20
        word_list_y = grid_top + 20
        
        for i, word in enumerate(words[:8]):  # Limit to 8 words
            draw.text((word_list_x, word_list_y + i * 30), 
                     f"• {word.upper()}", fill=self.page_gen.config.COLOR_BLACK, font=word_font)
        
        # Draw footer
        self.page_gen.draw_footer(draw, page_number)
        
        return img


class DotToDotGenerator(ActivityGenerator):
    """Generate dot-to-dot activities"""
    
    def generate(self, num_dots: int, page_number: int = 1, shape: str = "star") -> Image.Image:
        """Generate a dot-to-dot page"""
        img, draw = self.page_gen.create_base_page()
        
        # Draw header
        self.page_gen.draw_header(draw, "Dot-to-Dot Adventure")
        
        # Get content area
        left, top, right, bottom = self.page_gen.get_content_area()
        content_width = right - left
        content_height = bottom - top
        
        # Draw instruction
        inst_font = self.page_gen.get_font(22)
        instruction = f"Connect the dots from 1 to {num_dots} to reveal the picture!"
        bbox = draw.textbbox((0, 0), instruction, font=inst_font)
        inst_width = bbox[2] - bbox[0]
        draw.text((left + (content_width - inst_width) / 2, top + 10), 
                 instruction, fill=self.page_gen.config.COLOR_BLACK, font=inst_font)
        
        # Generate dot positions
        import math
        center_x = left + content_width / 2
        center_y = top + content_height / 2 + 20
        radius = min(content_width, content_height) / 3
        
        dot_font = self.page_gen.get_font(18, bold=True)
        dot_radius = 4
        
        for i in range(1, num_dots + 1):
            if shape == "star":
                # Star pattern
                angle = (i - 1) * (2 * math.pi / num_dots) - math.pi / 2
                r = radius if i % 2 == 1 else radius * 0.5
            else:
                # Circle pattern
                angle = (i - 1) * (2 * math.pi / num_dots) - math.pi / 2
                r = radius
            
            x = center_x + r * math.cos(angle)
            y = center_y + r * math.sin(angle)
            
            # Draw dot
            draw.ellipse([x - dot_radius, y - dot_radius,
                         x + dot_radius, y + dot_radius],
                        fill=self.page_gen.config.COLOR_BLACK)
            
            # Draw number
            num_text = str(i)
            bbox = draw.textbbox((0, 0), num_text, font=dot_font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
            
            # Position number near dot
            num_x = x + 10
            num_y = y - text_height / 2
            draw.text((num_x, num_y), num_text, 
                     fill=self.page_gen.config.COLOR_BLACK, font=dot_font)
        
        # Draw footer
        self.page_gen.draw_footer(draw, page_number)
        
        return img


class ColoringPatternGenerator(ActivityGenerator):
    """Generate coloring pattern activities"""
    
    def generate(self, pattern_type: str = "geometric", page_number: int = 1) -> Image.Image:
        """Generate a coloring pattern page"""
        img, draw = self.page_gen.create_base_page()
        
        # Draw header
        self.page_gen.draw_header(draw, "Coloring Fun")
        
        # Get content area
        left, top, right, bottom = self.page_gen.get_content_area()
        content_width = right - left
        content_height = bottom - top
        
        # Draw instruction
        inst_font = self.page_gen.get_font(22)
        instruction = "Color this beautiful pattern!"
        bbox = draw.textbbox((0, 0), instruction, font=inst_font)
        inst_width = bbox[2] - bbox[0]
        draw.text((left + (content_width - inst_width) / 2, top + 10), 
                 instruction, fill=self.page_gen.config.COLOR_BLACK, font=inst_font)
        
        # Draw pattern
        center_x = left + content_width / 2
        center_y = top + content_height / 2 + 20
        
        if pattern_type == "geometric":
            # Draw concentric shapes
            for i in range(5):
                size = 200 - i * 35
                draw.rectangle([center_x - size/2, center_y - size/2,
                              center_x + size/2, center_y + size/2],
                             outline=self.page_gen.config.COLOR_BLACK, width=2)
        
        elif pattern_type == "circles":
            # Draw overlapping circles
            import math
            num_circles = 6
            radius = 80
            for i in range(num_circles):
                angle = i * (2 * math.pi / num_circles)
                x = center_x + 60 * math.cos(angle)
                y = center_y + 60 * math.sin(angle)
                draw.ellipse([x - radius, y - radius, x + radius, y + radius],
                           outline=self.page_gen.config.COLOR_BLACK, width=2)
        
        else:  # mandala-like
            # Draw radial pattern
            import math
            num_petals = 8
            petal_length = 100
            for i in range(num_petals):
                angle = i * (2 * math.pi / num_petals)
                x1 = center_x
                y1 = center_y
                x2 = center_x + petal_length * math.cos(angle)
                y2 = center_y + petal_length * math.sin(angle)
                
                # Draw petal shape
                draw.ellipse([x2 - 30, y2 - 30, x2 + 30, y2 + 30],
                           outline=self.page_gen.config.COLOR_BLACK, width=2)
            
            # Center circle
            draw.ellipse([center_x - 40, center_y - 40, 
                         center_x + 40, center_y + 40],
                        outline=self.page_gen.config.COLOR_BLACK, width=2)
        
        # Draw footer
        self.page_gen.draw_footer(draw, page_number)
        
        return img


class AlphabetAdventureGenerator(ActivityGenerator):
    """Generate alphabet adventure activities"""
    
    def generate(self, letter: str, page_number: int = 1) -> Image.Image:
        """Generate an alphabet adventure page"""
        img, draw = self.page_gen.create_base_page()
        
        # Draw header
        self.page_gen.draw_header(draw, f"Letter {letter.upper()} Adventure")
        
        # Get content area
        left, top, right, bottom = self.page_gen.get_content_area()
        content_width = right - left
        content_height = bottom - top
        
        # Draw instruction
        inst_font = self.page_gen.get_font(20)
        instruction = f"Trace the letter and find words that start with {letter.upper()}!"
        bbox = draw.textbbox((0, 0), instruction, font=inst_font)
        inst_width = bbox[2] - bbox[0]
        draw.text((left + (content_width - inst_width) / 2, top + 5), 
                 instruction, fill=self.page_gen.config.COLOR_BLACK, font=inst_font)
        
        # Draw large letter for tracing (dotted outline)
        letter_font = self.page_gen.get_font(150, bold=True)
        bbox = draw.textbbox((0, 0), letter.upper(), font=letter_font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        letter_x = left + 50
        letter_y = top + 50
        
        # Draw dotted letter outline
        draw.text((letter_x, letter_y), letter.upper(), 
                 fill=self.page_gen.config.COLOR_WHITE, font=letter_font)
        
        # Draw outline with dashed effect
        for offset in [(0, 0), (2, 0), (0, 2), (2, 2)]:
            draw.text((letter_x + offset[0], letter_y + offset[1]), 
                     letter.upper(), fill=self.page_gen.config.COLOR_BLACK, font=letter_font)
        draw.text((letter_x + 1, letter_y + 1), letter.upper(), 
                 fill=self.page_gen.config.COLOR_WHITE, font=letter_font)
        
        # Draw practice lines
        line_y = letter_y + text_height + 30
        line_font = self.page_gen.get_font(16)
        draw.text((letter_x, line_y), "Practice writing:", 
                 fill=self.page_gen.config.COLOR_BLACK, font=line_font)
        
        for i in range(3):
            y = line_y + 30 + i * 40
            draw.line([(letter_x, y), (letter_x + 200, y)], 
                     fill=self.page_gen.config.COLOR_BLACK, width=1)
        
        # Draw word examples on the right
        word_x = left + content_width / 2 + 50
        word_y = top + 80
        word_font = self.page_gen.get_font(24)
        
        # Sample words (would be customized per letter)
        sample_words = {
            'A': ['Apple', 'Ant', 'Airplane'],
            'B': ['Ball', 'Bear', 'Boat'],
            'C': ['Cat', 'Car', 'Cake'],
        }
        
        words = sample_words.get(letter.upper(), ['Word1', 'Word2', 'Word3'])
        
        draw.text((word_x, word_y - 30), "Words:", 
                 fill=self.page_gen.config.COLOR_BLACK, font=self.page_gen.get_font(20, bold=True))
        
        for i, word in enumerate(words):
            draw.text((word_x, word_y + i * 45), f"• {word}", 
                     fill=self.page_gen.config.COLOR_BLACK, font=word_font)
        
        # Draw footer
        self.page_gen.draw_footer(draw, page_number)
        
        return img


# Example usage and testing
if __name__ == "__main__":
    print("Amazon KDP Activity Book Generator")
    print("=" * 50)
    
    # Create output directory
    os.makedirs("output", exist_ok=True)
    
    # Initialize page generator
    page_gen = BasePageGenerator()
    
    # Generate sample pages
    print("\nGenerating sample activity pages...")
    
    # Letter Maze
    letter_maze = LetterMazeGenerator(page_gen)
    img = letter_maze.generate(letter='A', page_number=1)
    page_gen.save_page(img, "letter_maze_A.png")
    
    # Number Maze
    number_maze = NumberMazeGenerator(page_gen)
    img = number_maze.generate(number=10, page_number=2)
    page_gen.save_page(img, "number_maze_10.png")
    
    # Word Search
    word_search = WordSearchGenerator(page_gen)
    img = word_search.generate(words=['CAT', 'DOG', 'BIRD', 'FISH', 'LION'], page_number=3)
    page_gen.save_page(img, "word_search.png")
    
    # Dot-to-Dot
    dot_to_dot = DotToDotGenerator(page_gen)
    img = dot_to_dot.generate(num_dots=12, page_number=4, shape='star')
    page_gen.save_page(img, "dot_to_dot_star.png")
    
    # Coloring Pattern
    coloring = ColoringPatternGenerator(page_gen)
    img = coloring.generate(pattern_type='circles', page_number=5)
    page_gen.save_page(img, "coloring_circles.png")
    
    # Alphabet Adventure
    alphabet = AlphabetAdventureGenerator(page_gen)
    img = alphabet.generate(letter='A', page_number=6)
    page_gen.save_page(img, "alphabet_adventure_A.png")
    
    print("\n" + "=" * 50)
    print("✓ Sample pages generated successfully!")
    print("Check the 'output' folder for PNG files.")
