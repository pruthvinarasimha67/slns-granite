"""
Generate authentic, high-resolution procedural granite textures and photographic visuals
for SLNS GRANITE with a Powder Blue, Crisp White, and Deep Navy Corporate Luxury aesthetic.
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
            var = (math.sin(x / 40.0) + math.cos(y / 40.0) + math.sin((x+y) / 60.0)) * 5
            nr = max(0, min(255, int(br + var + random.randint(-6, 6))))
            ng = max(0, min(255, int(bg + var + random.randint(-6, 6))))
            nb = max(0, min(255, int(bb + var + random.randint(-6, 6))))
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
                curr_y += int(math.tan(angle) * 30 + random.randint(-6, 6))
                points.append((curr_x, curr_y))
            vein_col = (max(0, br - 25), max(0, bg - 20), max(0, bb - 15))
            draw.line(points, fill=vein_col, width=random.randint(1, 2))

    # Step 4: Crystalline flecks
    if has_blue_flecks:
        blue_colors = [(180, 210, 245), (140, 185, 235), (255, 255, 255), (220, 235, 255)]
        num_blue = int(width * height * 0.003)
        for _ in range(num_blue):
            fx = random.randint(0, width - 1)
            fy = random.randint(0, height - 1)
            f_col = random.choice(blue_colors)
            r = random.choice([1, 2])
            draw.ellipse([fx - r, fy - r, fx + r, fy + r], fill=f_col)

    # Step 5: Smoothing and stone polish
    img = img.filter(ImageFilter.GaussianBlur(radius=0.6))
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(1.15)
    return img


def generate_all_sample_images():
    os.makedirs('static/images', exist_ok=True)
    os.makedirs('media/products', exist_ok=True)
    os.makedirs('media/gallery', exist_ok=True)

    print("Generating Professional Powder Blue Hero & Banner Textures...")
    # Hero Background: Luminous Powder Blue Architectural Stone Slab Texture
    hero_img = create_granite_texture(
        1920, 1080,
        base_color=(234, 242, 250),
        grain_colors=[(215, 228, 242), (195, 215, 235), (160, 190, 220), (250, 253, 255), (130, 170, 210)],
        speck_density=0.15,
        has_veins=True,
        has_blue_flecks=True
    )
    draw_hero = ImageDraw.Draw(hero_img, "RGBA")
    # Soft powder blue gradient wash for text legibility
    draw_hero.rectangle([0, 0, 1920, 1080], fill=(240, 246, 253, 100))
    hero_img.save('static/images/hero_granite_bg.jpg', quality=92)

    # Secondary Banner Texture
    banner_img = create_granite_texture(
        1600, 600,
        base_color=(226, 236, 248),
        grain_colors=[(205, 222, 240), (180, 205, 230), (145, 180, 215), (252, 254, 255)],
        speck_density=0.14,
        has_veins=True,
        has_blue_flecks=True
    )
    banner_img.save('static/images/banner_granite_bg.jpg', quality=90)

    # Brand Logo with Royal Cobalt Diamond, White "S", Deep Slate-Navy Title, and Royal Blue Subtitle
    logo_img = Image.new('RGBA', (340, 80), (0, 0, 0, 0))
    draw_logo = ImageDraw.Draw(logo_img)
    diamond = [(25, 40), (45, 20), (65, 40), (45, 60)]
    draw_logo.polygon(diamond, fill=(29, 78, 216, 255), outline=(37, 99, 235, 255))
    draw_logo.line([(45, 20), (45, 60)], fill=(255, 255, 255, 220), width=2)
    draw_logo.line([(25, 40), (65, 40)], fill=(255, 255, 255, 220), width=2)
    draw_logo.text((80, 22), "SLNS GRANITE", fill=(15, 23, 42))
    draw_logo.text((80, 44), "ANANTAPUR • BUILT FROM STONE", fill=(29, 78, 216))
    logo_img.save('static/images/logo.png')

    print("Hero and branding textures updated for Powder Blue Corporate UI.")

if __name__ == '__main__':
    generate_all_sample_images()
