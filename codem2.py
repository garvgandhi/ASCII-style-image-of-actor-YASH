import os
from PIL import Image

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(BASE_DIR, "yash.jpg")

image = Image.open(image_path)


# Step 2: Convert to grayscale
gray_image = image.convert("L")

# Step 3: Resize image (important for ASCII)
width, height = gray_image.size
new_width = 100
new_height = int(height * (new_width / width) * 0.55)
gray_image = gray_image.resize((new_width, new_height))

# Step 4: ASCII characters (dark → light)
ascii_chars = "@#%*+=-:. "

# Step 5: Convert pixels to ASCII
pixels = gray_image.getdata()
ascii_art = ""

for i in range(len(pixels)):
    pixel = pixels[i]

    # Map pixel value (0–255) to ASCII index
    if pixel < 25:
        ascii_art += ascii_chars[0]
    elif pixel < 50:
        ascii_art += ascii_chars[1]
    elif pixel < 75:
        ascii_art += ascii_chars[2]
    elif pixel < 100:
        ascii_art += ascii_chars[3]
    elif pixel < 125:
        ascii_art += ascii_chars[4]
    elif pixel < 150:
        ascii_art += ascii_chars[5]
    elif pixel < 175:
        ascii_art += ascii_chars[6]
    elif pixel < 200:
        ascii_art += ascii_chars[7]
    elif pixel < 225:
        ascii_art += ascii_chars[8]
    else:
        ascii_art += ascii_chars[9]

    # New line after width pixels
    if (i + 1) % new_width == 0:
        ascii_art += "\n"

# Step 6: Print ASCII Art
print(ascii_art)
