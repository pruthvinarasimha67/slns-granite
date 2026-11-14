"""
Generate authentic, high-resolution procedural granite textures and photographic visuals
for SLNS GRANITE with a White, Blue, and Black luxury industrial aesthetic.
"""

import os
import random
import math
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

random.seed(42)

def create_granite_texture(width, height, base_color, grain_colors, speck_density=0.15, has_veins=False, has_blue_flecks=False):
    """
    Generate high-resolution realistic natural granite texture with crystalline flecks,
    mineral quartz inclusions, and stone depth.
    """
    img = Image.new('RGB', (width, height), base_color)
    pixels = img.load()

    # Step 1: Base mineral variation
    br, bg, bb = base_color
    for y in range(height):
        for x in range(width):
            var = (math.sin(x / 40.0) + math.cos(y / 40.0) + math.sin((x+y) / 60.0)) * 6
            nr = max(0, min(255, int(br + var + random.randint(-8, 8))))
            ng = max(0, min(255, int(bg + var + random.randint(-8, 8))))
            nb = max(0, min(255, int(bb + var + random.randint(-8, 8))))
            pixels[x, y] = (nr, ng, nb)

    # Step 2: Crystalline mineral grains
    draw = ImageDraw.Draw(img)
    num_grains = int(width * height * speck_density)
    for _ in range(num_grains):
        gx = random.randint(0, width - 1)
        gy = random.randint(0, height - 1)
        g_col = random.choice(grain_colors)
        radius = random.choice([1, 1, 1, 2, 2, 3])
        draw.ellipse([gx - radius, gy - radius, gx + radius, gy + radius], fill=g_col)

    # Step 3: Natural stone fissures / veining
    if has_veins:
        for _ in range(3):
            vx = random.randint(0, width // 2)
            vy = random.randint(0, height)
            points = [(vx, vy)]
            curr_x, curr_y = vx, vy
            angle = random.uniform(-0.3, 0.4)
            for _ in range(30):
                curr_x += random.randint(15, 45)
                curr_y += int(math.tan(angle) * 30 + random.randint(-8, 8))
                points.append((curr_x, curr_y))
            vein_col = (max(0, br - 20), max(0, bg - 20), max(0, bb - 15))
            draw.line(points, fill=vein_col, width=random.randint(1, 3))

    # Step 4: Ice blue / sapphire crystalline flecks
    if has_blue_flecks:
        blue_colors = [(96, 165, 250), (59, 130, 246), (147, 197, 253), (255, 255, 255)]
        num_blue = int(width * height * 0.0035)
        for _ in range(num_blue):
            fx = random.randint(0, width - 1)
            fy = random.randint(0, height - 1)
            f_col = random.choice(blue_colors)
            r = random.choice([1, 2, 2])
            draw.ellipse([fx - r, fy - r, fx + r, fy + r], fill=f_col)

    # Step 5: Smoothing and stone polish
    img = img.filter(ImageFilter.GaussianBlur(radius=0.7))
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(1.22)
    return img


def add_stone_slab_frame(img, title, category_name="", finish="Polished"):
    w, h = img.size
    draw = ImageDraw.Draw(img)

    # Subtle inner bevel border
    draw.rectangle([6, 6, w - 7, h - 7], outline=(255, 255, 255, 30), width=1)
    draw.rectangle([12, 12, w - 13, h - 13], outline=(10, 15, 25, 80), width=1)

    # Subtle bottom corner watermark badge in White & Blue & Black
    badge_w, badge_h = 160, 24
    bx, by = w - badge_w - 16, h - badge_h - 16
    draw.rectangle([bx, by, bx + badge_w, by + badge_h], fill=(11, 15, 24, 210))
    draw.rectangle([bx, by, bx + badge_w, by + badge_h], outline=(59, 130, 246, 180), width=1)
    draw.text((bx + 12, by + 6), f"SLNS • {finish}", fill=(240, 245, 255))
    return img


def generate_all_sample_images():
    os.makedirs('static/images', exist_ok=True)
    os.makedirs('media/products', exist_ok=True)
    os.makedirs('media/gallery', exist_ok=True)

    print("Generating White, Blue, and Black Hero & Banner Textures...")
    # Hero Background: Rich Midnight Obsidian Stone with Sapphire and Silver-White Crystalline Depth
    hero_img = create_granite_texture(
        1920, 1080,
        base_color=(10, 13, 20),
        grain_colors=[(6, 8, 14), (25, 35, 52), (45, 68, 105), (85, 135, 205), (245, 250, 255)],
        speck_density=0.18,
        has_veins=True,
        has_blue_flecks=True
    )
    draw_hero = ImageDraw.Draw(hero_img, "RGBA")
    draw_hero.rectangle([0, 0, 1920, 1080], fill=(7, 9, 14, 150))
    hero_img.save('static/images/hero_granite_bg.jpg', quality=92)

    # Secondary Banner Texture
    banner_img = create_granite_texture(
        1600, 600,
        base_color=(14, 19, 28),
        grain_colors=[(8, 11, 18), (30, 42, 64), (55, 80, 120), (130, 175, 235), (240, 245, 255)],
        speck_density=0.16,
        has_veins=True,
        has_blue_flecks=True
    )
    banner_img.save('static/images/banner_granite_bg.jpg', quality=90)

    # Brand Logo with White, Royal Blue, and Obsidian Black
    logo_img = Image.new('RGBA', (340, 80), (0, 0, 0, 0))
    draw_logo = ImageDraw.Draw(logo_img)
    diamond = [(25, 40), (45, 20), (65, 40), (45, 60)]
    draw_logo.polygon(diamond, fill=(37, 99, 235, 255), outline=(255, 255, 255, 255))
    draw_logo.line([(45, 20), (45, 60)], fill=(11, 16, 26, 255), width=2)
    draw_logo.line([(25, 40), (65, 40)], fill=(11, 16, 26, 255), width=2)
    draw_logo.text((80, 22), "SLNS GRANITE", fill=(255, 255, 255))
    draw_logo.text((80, 44), "ANANTAPUR • BUILT FROM STONE", fill=(96, 165, 250))
    logo_img.save('static/images/logo.png')

    print("Hero and branding textures updated for White, Blue, and Black UI.")

if __name__ == '__main__':
    generate_all_sample_images()
