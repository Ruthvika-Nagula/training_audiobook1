# agents/visualizer.py
from PIL import Image, ImageDraw, ImageFont
import os
import textwrap

def create_slide(module_title, text_content, output_folder="output"):
    """
    Creates a visually appealing infographic-style slide.
    """
    print(f"🖼️  Generating enhanced visual for: {module_title}")

    # --- Slide Configuration ---
    WIDTH, HEIGHT = 1280, 720
    BACKGROUND_COLOR_START = (240, 245, 255) # Lightest blue
    BACKGROUND_COLOR_END = (210, 225, 255)   # Light blue
    TITLE_COLOR = (20, 40, 80)               # Dark navy blue
    TEXT_COLOR = (50, 50, 70)                # Dark grey
    FOOTER_TEXT = "Innovate Inc. | Confidential"
    FOOTER_COLOR = (150, 160, 180)           # Medium grey

    # --- Create a Gradient Background ---
    image = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND_COLOR_START)
    draw = ImageDraw.Draw(image)

    # Calculate and draw the gradient
    for i in range(HEIGHT):
        blend = i / HEIGHT
        r = int(BACKGROUND_COLOR_START[0] * (1 - blend) + BACKGROUND_COLOR_END[0] * blend)
        g = int(BACKGROUND_COLOR_START[1] * (1 - blend) + BACKGROUND_COLOR_END[1] * blend)
        b = int(BACKGROUND_COLOR_START[2] * (1 - blend) + BACKGROUND_COLOR_END[2] * blend)
        draw.line([(0, i), (WIDTH, i)], fill=(r, g, b))

    # --- Font Selection ---
    # Try to load a modern font, with a fallback to the default.
    try:
        title_font = ImageFont.truetype("Roboto-Bold.ttf", 60)
        body_font = ImageFont.truetype("Roboto-Regular.ttf", 32)
        footer_font = ImageFont.truetype("Roboto-Regular.ttf", 20)
    except IOError:
        try:
            # Fallback for systems that have Calibri (like Windows)
            title_font = ImageFont.truetype("Calibri.ttf", 60)
            body_font = ImageFont.truetype("Calibri.ttf", 32)
            footer_font = ImageFont.truetype("Calibri.ttf", 20)
        except IOError:
            # If no good fonts are found, use the default
            print("LOG: Professional fonts not found, using default.")
            title_font = ImageFont.load_default()
            body_font = ImageFont.load_default()
            footer_font = ImageFont.load_default()

    # --- Draw Title ---
    title_bbox = draw.textbbox((0, 0), module_title, font=title_font)
    title_width = title_bbox[2] - title_bbox[0]
    title_x = (WIDTH - title_width) / 2
    draw.text((title_x, 100), module_title, font=title_font, fill=TITLE_COLOR)

    # --- Draw Body Text with Wrapping ---
    # Wrap text to fit within a 90% margin
    margin = WIDTH * 0.1
    max_text_width = WIDTH - (2 * margin)
    
    # Use the textwrap library for reliable wrapping
    avg_char_width = body_font.getlength("a")
    wrap_width = int(max_text_width / avg_char_width)
    
    wrapped_text = textwrap.fill(text_content, width=wrap_width)

    body_bbox = draw.multiline_textbbox((0, 0), wrapped_text, font=body_font, align="center")
    body_width = body_bbox[2] - body_bbox[0]
    body_height = body_bbox[3] - body_bbox[1]
    
    body_x = (WIDTH - body_width) / 2
    body_y = 220 # Position below the title
    
    draw.multiline_text((margin, body_y), wrapped_text, font=body_font, fill=TEXT_COLOR, align="center", spacing=10)
    
    # --- Draw Footer ---
    footer_bbox = draw.textbbox((0, 0), FOOTER_TEXT, font=footer_font)
    footer_width = footer_bbox[2] - footer_bbox[0]
    footer_x = (WIDTH - footer_width) / 2
    footer_y = HEIGHT - 50
    draw.text((footer_x, footer_y), FOOTER_TEXT, font=footer_font, fill=FOOTER_COLOR)

    # --- Save the Image ---
    file_path = os.path.join(output_folder, f"{module_title.replace(' ', '_')}.png")
    image.save(file_path)
    print(f"   -> Saved enhanced image to {file_path}")
    return file_path

