import os
import random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps

BASE_DIR = Path(__file__).resolve().parent
DB_DIR = BASE_DIR / "database" / "images"
QUERY_DIR = BASE_DIR / "test_queries"

DB_DIR.mkdir(parents=True, exist_ok=True)
QUERY_DIR.mkdir(parents=True, exist_ok=True)

def make_sample_image(idx: int, size=(640, 480)) -> Image.Image:
    """Create 5 distinct synthetic images with shapes, gradients, and text."""
    w, h = size
    palettes = [
        ((25, 42, 86), (235, 140, 60), (245, 245, 245)),
        ((20, 90, 75), (240, 200, 80), (255, 255, 255)),
        ((95, 25, 65), (70, 190, 210), (250, 240, 220)),
        ((40, 45, 55), (210, 75, 90), (235, 240, 245)),
        ((110, 75, 30), (65, 120, 195), (255, 250, 235)),
    ]
    c1, c2, fg = palettes[idx % len(palettes)]

    # Gradient background
    arr = np.zeros((h, w, 3), dtype=np.uint8)
    for y in range(h):
        t = y / max(h - 1, 1)
        arr[y, :] = [int(c1[i] * (1 - t) + c2[i] * t) for i in range(3)]
    img = Image.fromarray(arr)
    draw = ImageDraw.Draw(img)

    # Geometric landmarks (good for feature/perceptual matching)
    rng = random.Random(100 + idx)
    for _ in range(6):
        x0 = rng.randint(20, w - 180)
        y0 = rng.randint(20, h - 180)
        x1 = x0 + rng.randint(60, 160)
        y1 = y0 + rng.randint(60, 160)
        color = tuple(rng.randint(40, 240) for _ in range(3))
        if rng.random() < 0.5:
            draw.ellipse([x0, y0, x1, y1], fill=color, outline=fg, width=3)
        else:
            draw.rectangle([x0, y0, x1, y1], fill=color, outline=fg, width=3)

    draw.text((28, 24), f"ORIGINAL #{idx + 1}", fill=fg)
    return img

def apply_plagiarism_transform(img: Image.Image, mode: int) -> Image.Image:
    """5 typical plagiarism/modification attacks."""
    w, h = img.size
    if mode == 0:
        # 1. Crop + resize
        crop = img.crop((int(w * 0.12), int(h * 0.10), int(w * 0.92), int(h * 0.90)))
        return crop.resize((w, h), Image.Resampling.BILINEAR)
    elif mode == 1:
        # 2. Rotation + slight border
        rot = img.rotate(7.5, expand=False, fillcolor=(20, 20, 20))
        return ImageEnhance.Contrast(rot).enhance(1.18)
    elif mode == 2:
        # 3. Horizontal flip (mirror)
        return ImageOps.mirror(img)
    elif mode == 3:
        # 4. Heavy compression + blur + brightness shift
        out = img.filter(ImageFilter.GaussianBlur(radius=1.8))
        out = ImageEnhance.Brightness(out).enhance(0.82)
        return out
    else:
        # 5. Watermark / overlay bar + noise
        out = img.copy()
        draw = ImageDraw.Draw(out)
        draw.rectangle([0, h - 70, w, h], fill=(15, 15, 15))
        draw.text((24, h - 48), "REPOSTED / WATERMARK", fill=(255, 255, 255))
        arr = np.array(out, dtype=np.int16)
        noise = np.random.default_rng(42).normal(0, 12, arr.shape)
        arr = np.clip(arr + noise, 0, 255).astype(np.uint8)
        return Image.fromarray(arr)

def main():
    names = ["img_01.jpg", "img_02.jpg", "img_03.jpg", "img_04.jpg", "img_05.jpg"]
    for i, name in enumerate(names):
        orig = make_sample_image(i)
        orig_path = DB_DIR / name
        orig.save(orig_path, quality=95)

        mod = apply_plagiarism_transform(orig, i)
        mod_path = QUERY_DIR / f"query_{i + 1}_{name}"
        mod.save(mod_path, quality=65)
        

    print(f"Done. Originals: {DB_DIR} | Queries: {QUERY_DIR}")
    print("\nDataset généré avec succès !")
    print(f"Nombre d'images originales : {len(list(DB_DIR.glob('*.jpg')))}")
    print(f"Nombre d'images modifiées : {len(list(QUERY_DIR.glob('*.jpg')))}")

if __name__ == "__main__":
    main()