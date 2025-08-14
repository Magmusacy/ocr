from PIL import Image
from matplotlib.pyplot import margins

from fonts.generate_letters import get_file_name

def create_text_image(text, directory_path):
    line_spacing = 10

    lines = text.split('\n')
    line_widths = []
    line_heights = []

    for line in lines:
        line_width = 0
        line_height = 0

        for char in line:
            if char == ' ':
                line_width += 20
                continue
            image = Image.open(get_file_name(directory_path, char))
            line_width += image.width
            line_height = max(image.height, line_height)

        line_widths.append(line_width)
        line_heights.append(line_height)

    text_width = max(line_widths) if line_widths else 0
    text_height = sum(line_heights) + (len(lines) - 1) * line_spacing
    image_width = text_width + 200
    image_height = text_height + 200

    image = Image.new("RGB", (image_width, image_height), (255, 255, 255))
    y_offset = 100
    for line_idx, line in enumerate(lines):
        x_offset = 100
        for char in line:
            if char == ' ':
                x_offset += 20
                continue
            path = get_file_name(directory_path, char)
            char_image = Image.open(path).convert('RGB')
            image.paste(char_image, (x_offset, y_offset))
            x_offset += char_image.width
        if line_idx < len(line_heights):
            y_offset += line_heights[line_idx] + line_spacing
    return image

with open("johnny_speech.txt", "r") as f:
    text = f.read()
    create_text_image(text, "DejaVuSans").save("DejaVuSans/johnny_speech.png")
    create_text_image(text, "DejaVuSerif").save("DejaVuSerif/johnny_speech.png")
    create_text_image(text, "OCR_A").save("OCR_A/johnny_speech.png")
