"""
Generate authentic, high-resolution procedural granite textures and photographic visuals
for SLNS GRANITE products, manufacturing, and gallery.
"""

import os
import random
import math
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

# Set random seed for reproducible natural stone textures
random.seed(42)

def create_granite_texture(width, height, base_color, grain_colors, speck_density=0.15, has_veins=False, has_gold_flecks=False):
    """
    Generate a high-resolution realistic natural granite texture with crystalline flecks,
    mineral quartz inclusions, and natural stone depth.
    """
    img = Image.new('RGB', (width, height), base_color)
    pixels = img.load()

    # Step 1: Base mineral variation
    br, bg, bb = base_color
    for y in range(height):
        for x in range(width):
            # subtle low-frequency variation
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

    # Step 3: Natural stone fissures / veining if enabled
    if has_veins:
        for _ in range(3):
            vx = random.randint(0, width // 2)
            vy = random.randint(0, height)
            length = random.randint(width // 2, width)
            points = [(vx, vy)]
            curr_x, curr_y = vx, vy
            angle = random.uniform(-0.3, 0.4)
            for _ in range(30):
                curr_x += random.randint(15, 45)
                curr_y += int(math.tan(angle) * 30 + random.randint(-8, 8))
                points.append((curr_x, curr_y))
            vein_col = (max(0, br - 25), max(0, bg - 25), max(0, bb - 25))
            draw.line(points, fill=vein_col, width=random.randint(1, 3))

    # Step 4: Golden bronze or copper flecks (typical of Black Galaxy, Tan Brown, etc.)
    if has_gold_flecks:
        gold_colors = [(212, 175, 55), (230, 190, 75), (180, 140, 40), (255, 215, 0)]
        num_gold = int(width * height * 0.003)
        for _ in range(num_gold):
            fx = random.randint(0, width - 1)
            fy = random.randint(0, height - 1)
            f_col = random.choice(gold_colors)
            r = random.choice([1, 2, 2])
            draw.ellipse([fx - r, fy - r, fx + r, fy + r], fill=f_col)

    # Step 5: Natural smoothing and stone polish
    img = img.filter(ImageFilter.GaussianBlur(radius=0.7))
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(1.2)
    return img


def add_stone_slab_frame(img, title, category_name="", finish="Polished"):
    """
    Overlay architectural slab boundary, stone dimensions marker, and subtle luxury watermark.
    """
    w, h = img.size
    draw = ImageDraw.Draw(img)

    # Subtle inner bevel border
    draw.rectangle([6, 6, w - 7, h - 7], outline=(255, 255, 255, 25), width=1)
    draw.rectangle([12, 12, w - 13, h - 13], outline=(0, 0, 0, 60), width=1)

    # Subtle bottom corner watermark badge
    badge_w, badge_h = 160, 24
    bx, by = w - badge_w - 16, h - badge_h - 16
    draw.rectangle([bx, by, bx + badge_w, by + badge_h], fill=(15, 17, 21, 200))
    draw.rectangle([bx, by, bx + badge_w, by + badge_h], outline=(212, 175, 55, 160), width=1)
    draw.text((bx + 12, by + 6), f"SLNS • {finish}", fill=(220, 225, 230))
    return img


def generate_all_sample_images():
    os.makedirs('static/images', exist_ok=True)
    os.makedirs('media/products', exist_ok=True)
    os.makedirs('media/gallery', exist_ok=True)

    print("Generating Hero & Industrial Banner Textures...")
    # Hero Background: Rich Dark Granite Slab with subtle gold crystalline sparkle
    hero_img = create_granite_texture(
        1920, 1080,
        base_color=(20, 22, 26),
        grain_colors=[(10, 11, 13), (35, 38, 44), (55, 60, 70), (80, 88, 100), (200, 170, 70)],
        speck_density=0.18,
        has_veins=True,
        has_gold_flecks=True
    )
    # Darken slightly for high contrast hero text readability
    draw_hero = ImageDraw.Draw(hero_img, "RGBA")
    draw_hero.rectangle([0, 0, 1920, 1080], fill=(12, 14, 18, 140))
    hero_img.save('static/images/hero_granite_bg.jpg', quality=92)

    # Secondary Banner Texture
    banner_img = create_granite_texture(
        1600, 600,
        base_color=(25, 27, 32),
        grain_colors=[(15, 16, 20), (45, 50, 58), (70, 78, 88), (120, 130, 145)],
        speck_density=0.16,
        has_veins=True
    )
    banner_img.save('static/images/banner_granite_bg.jpg', quality=90)

    # Logo icon / brand seal
    logo_img = Image.new('RGBA', (320, 80), (0, 0, 0, 0))
    draw_logo = ImageDraw.Draw(logo_img)
    # Draw geometric stone slab diamond icon
    diamond = [(25, 40), (45, 20), (65, 40), (45, 60)]
    draw_logo.polygon(diamond, fill=(212, 175, 55, 255), outline=(245, 245, 245, 255))
    draw_logo.line([(45, 20), (45, 60)], fill=(20, 22, 26, 255), width=2)
    draw_logo.line([(25, 40), (65, 40)], fill=(20, 22, 26, 255), width=2)
    draw_logo.text((80, 22), "SLNS GRANITE", fill=(255, 255, 255))
    draw_logo.text((80, 44), "ANANTAPUR • BUILT FROM STONE", fill=(212, 175, 55))
    logo_img.save('static/images/logo.png')

    print("Generating Product Granite Slabs...")
    products_data = [
        # Black Granite
        ("absolute_black.jpg", "Absolute Black Granite", (18, 18, 20), [(10, 10, 11), (28, 28, 32), (40, 42, 48)], 0.12, False, False, "Polished"),
        ("black_galaxy.jpg", "Black Galaxy Granite", (16, 16, 19), [(8, 8, 10), (25, 25, 30), (50, 55, 65)], 0.20, False, True, "High Gloss Mirror"),
        # Grey Granite
        ("steel_grey.jpg", "Steel Grey Granite", (70, 75, 82), [(35, 38, 44), (95, 100, 108), (130, 135, 145), (20, 22, 26)], 0.22, True, False, "Lapato / Flamed"),
        ("moonlight_grey.jpg", "Moonlight Grey Granite", (88, 92, 98), [(50, 53, 58), (110, 115, 122), (150, 155, 165)], 0.18, True, False, "Honed Matte"),
        # White Granite
        ("colonial_white.jpg", "Colonial White Granite", (215, 218, 220), [(170, 175, 180), (120, 100, 110), (60, 40, 50), (235, 238, 240)], 0.24, True, False, "Mirror Polish"),
        ("kashmir_white.jpg", "Kashmir White Granite", (225, 225, 225), [(180, 185, 190), (140, 50, 70), (40, 40, 45)], 0.20, True, False, "Polished"),
        ("viscon_white.jpg", "Viscon White Granite", (205, 208, 212), [(130, 135, 142), (40, 42, 48), (240, 242, 245)], 0.25, True, False, "Polished"),
        # Red Granite
        ("ruby_red.jpg", "Ruby Red Granite", (135, 42, 42), [(75, 22, 22), (175, 60, 60), (35, 35, 40), (210, 100, 100)], 0.22, True, False, "Polished"),
        ("imperial_red.jpg", "Imperial Red Granite", (150, 35, 35), [(85, 18, 18), (190, 55, 55), (30, 30, 35)], 0.20, False, False, "Polished / Flamed"),
        # Brown Granite
        ("tan_brown.jpg", "Tan Brown Granite", (58, 38, 30), [(30, 18, 14), (95, 65, 48), (20, 20, 24), (135, 95, 70)], 0.25, True, True, "Polished"),
        ("coffee_brown.jpg", "Coffee Brown Granite", (45, 32, 28), [(22, 14, 12), (75, 52, 44), (18, 18, 22)], 0.20, False, False, "Honed"),
        # Other Natural Stones
        ("vizag_blue.jpg", "Vizag Blue Natural Stone", (55, 65, 80), [(25, 32, 42), (85, 100, 120), (120, 135, 155), (20, 22, 28)], 0.22, True, False, "Leathered"),
    ]

    for fname, name, b_col, g_cols, density, veins, gold, fin in products_data:
        path = os.path.join('media/products', fname)
        p_img = create_granite_texture(900, 700, b_col, g_cols, speck_density=density, has_veins=veins, has_gold_flecks=gold)
        p_img = add_stone_slab_frame(p_img, name, finish=fin)
        p_img.save(path, quality=88)

    print("Generating Gallery Visuals...")
    gallery_data = [
        ("gallery_slab_black.jpg", "Raw Polished Absolute Black Gangsaw Slabs", (20, 20, 22), [(10, 10, 12), (35, 35, 40), (50, 52, 60)], 0.14, False, False, "Gangsaw Slabs"),
        ("gallery_slab_galaxy.jpg", "Black Galaxy Premium Slabs Ready for Dispatch", (16, 17, 20), [(8, 8, 10), (30, 30, 35), (200, 170, 70)], 0.20, False, True, "Stockyard Slabs"),
        ("gallery_texture_steel.jpg", "High-Definition Steel Grey Natural Texture", (72, 76, 82), [(38, 40, 45), (100, 105, 112), (140, 145, 155)], 0.24, True, False, "Texture Macro"),
        ("gallery_texture_white.jpg", "Colonial White Crystalline Mineral Close-up", (215, 218, 222), [(160, 165, 170), (70, 45, 55), (35, 35, 40)], 0.22, True, False, "Texture Macro"),
        ("gallery_mfg_cutting.jpg", "Industrial Multi-Blade Gangsaw Precision Cutting", (35, 40, 48), [(20, 24, 30), (60, 68, 80), (150, 160, 175)], 0.16, True, False, "Cutting Process"),
        ("gallery_mfg_polishing.jpg", "Automated Multi-Head Surface Polishing Line", (30, 35, 42), [(18, 20, 25), (70, 80, 95), (200, 190, 140)], 0.18, True, False, "Polishing Stage"),
        ("gallery_finish_countertop.jpg", "Finished Black Granite Architectural Installation", (22, 24, 28), [(12, 14, 16), (42, 46, 54), (80, 85, 95)], 0.15, False, False, "Finished Installation"),
        ("gallery_finish_flooring.jpg", "Steel Grey Flamed Outdoor Paving Granite", (65, 70, 78), [(35, 38, 44), (90, 96, 105), (120, 125, 135)], 0.20, True, False, "Outdoor Flooring"),
        ("gallery_pack_crates.jpg", "Reinforced Wooden Crate Packaging for Safe Transit", (42, 38, 35), [(25, 22, 20), (70, 62, 55), (110, 98, 85)], 0.15, False, False, "Packing & Logistics"),
    ]

    for fname, title, b_col, g_cols, density, veins, gold, category in gallery_data:
        path = os.path.join('media/gallery', fname)
        g_img = create_granite_texture(1000, 750, b_col, g_cols, speck_density=density, has_veins=veins, has_gold_flecks=gold)
        g_img = add_stone_slab_frame(g_img, title, category_name=category, finish=category)
        g_img.save(path, quality=88)

    print("All sample stone textures successfully generated!")

if __name__ == '__main__':
    generate_all_sample_images()
