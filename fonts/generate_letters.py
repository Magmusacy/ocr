import os
from PIL import Image, ImageFont, ImageDraw

def font_characteristics(font, characters):
    ascent = descent = 0
    for char in characters:
        _, top, _, bottom = font.getbbox(char)
        ascent = max(ascent, -top)
        descent = max(descent, bottom)

    height = ascent + descent

    return ascent, descent, height

def get_file_name(directory_path, char):
    characters = {"a": "a", "b": "b", "c": "c", "d": "d", "e": "e",
     "f": "f", "g": "g", "h": "h", "i": "i", "j": "j",
     "k": "k", "l": "l", "m": "m", "n": "n", "o": "o",
     "p": "p", "q": "q", "r": "r", "s": "s", "t": "t",
     "u": "u", "v": "v", "w": "w", "x": "x", "y": "y",
     "z": "z",
     '0': '0', '1': '1', '2': '2', '3': '3', '4': '4',
     '5': '5', '6': '6', '7': '7', '8': '8', '9': '9',
     ',': 'comma', '.': 'dot', '!': 'exclamation', '?': 'question'}

    if char not in characters:
        raise ValueError(f"Character '{char}' is not supported.")
    return os.path.join(directory_path, characters[char] + ".png")

def extract(font_path, output_dir):
    chars = "abcdefghijklmnopqrstuvwxyz0123456789,.!?"
    desired_height = 32
    real_font_size = desired_height
    font = ImageFont.truetype(font_path, size=desired_height)

    _, _, height = font_characteristics(font, chars)

    if height > desired_height:
        scale_factor = desired_height / height
        real_font_size = desired_height * scale_factor
        font = ImageFont.truetype(font_path, size=int(real_font_size))

    ascent, _, height = font_characteristics(font, chars)
    vertical_margin = (desired_height - height) // 2
    new_baseline = vertical_margin + ascent

    os.makedirs(output_dir, exist_ok=True)
    for char in chars:
        left, _, right, _ = font.getbbox(char)
        char_width = max(right - left, 1)
        img = Image.new("L", (char_width, desired_height), 255)
        draw = ImageDraw.Draw(img)
        draw.text((-left, new_baseline), char, font=font, fill=0)
        img.save(get_file_name(output_dir, char))

if __name__ == "__main__":
    extract("./DejaVuSans.ttf", "DejaVuSans")
    extract("./DejaVuSerif.ttf", "DejaVuSerif")
    extract("./OCR_A.ttf", "OCR_A")

