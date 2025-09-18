# birthday_gif.py
# Generate a Happy Birthday GIF with glowing rainbow text & confetti overlay

from PIL import Image, ImageDraw, ImageFont
import numpy as np
import random
import os

# === CONFIG ===
INPUT_IMAGE = "birthday_photo.png"   # replace with your image filename
OUTPUT_GIF = "happy_birthday.gif"
FRAME_COUNT = 25
FRAME_SIZE = (500, 700)  # width, height
TEXT = "🎉🎂 HAPPY BIRTHDAY! 🎂🎉"

def rainbow_color(i, total):
    """Return an RGB color cycling through rainbow."""
    hue = (i / total) % 1.0
    rgb = np.array(Image.new("HSV", (1,1), (int(hue*255),255,255)).convert("RGB"))[0][0]
    return tuple(rgb.tolist())

def create_frames():
    base_img = Image.open(INPUT_IMAGE).convert("RGBA")
    base_img = base_img.resize(FRAME_SIZE)
    frames = []

    # Try bold font, fallback to default
    try:
        font = ImageFont.truetype("arialbd.ttf", 48)
    except:
        font = ImageFont.load_default()

    for i in range(FRAME_COUNT):
        # Zoom effect
        scale = 1 + i * 0.02
        new_size = (int(FRAME_SIZE[0] * scale), int(FRAME_SIZE[1] * scale))
        frame = base_img.resize(new_size, Image.Resampling.LANCZOS)

        # Crop back to original size
        left = (frame.width - FRAME_SIZE[0]) // 2
        top = (frame.height - FRAME_SIZE[1]) // 2
        frame = frame.crop((left, top, left + FRAME_SIZE[0], top + FRAME_SIZE[1]))

        draw = ImageDraw.Draw(frame)

        # Dynamic rainbow color for text
        color = rainbow_color(i, FRAME_COUNT)

        # Calculate text position
        text_w, text_h = draw.textsize(TEXT, font=font)
        x_text = (FRAME_SIZE[0] - text_w) / 2
        y_text = FRAME_SIZE[1] * 0.1

        # Glow effect (draw multiple times with offsets)
        for glow_size in range(8, 0, -2):
            glow_color = (255, 255, 255, 80)
            for dx, dy in [(-glow_size, -glow_size), (glow_size, -glow_size),
                           (-glow_size, glow_size), (glow_size, glow_size)]:
                draw.text((x_text + dx, y_text + dy), TEXT, font=font, fill=glow_color)

        # Main rainbow text
        draw.text((x_text, y_text), TEXT, font=font, fill=color)

        # Add confetti
        for _ in range(40):
            x = random.randint(0, FRAME_SIZE[0])
            y = (i * 30 + random.randint(0, 50)) % FRAME_SIZE[1]
            confetti_color = tuple(np.random.randint(0, 256, size=3).tolist())
            draw.ellipse((x, y, x+6, y+6), fill=confetti_color)

        frames.append(frame)

    return frames

def main():
    if not os.path.exists(INPUT_IMAGE):
        print(f"❌ Error: {INPUT_IMAGE} not found. Please add your photo in this folder.")
        return

    frames = create_frames()
    frames[0].save(
        OUTPUT_GIF,
        save_all=True,
        append_images=frames[1:],
        duration=150,
        loop=0
    )
    print(f"✅ Done! GIF saved as {OUTPUT_GIF}")

if __name__ == "__main__":
    main()

