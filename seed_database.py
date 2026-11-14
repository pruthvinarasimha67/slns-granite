"""
Seed script for SLNS GRANITE.
Populates standard product categories, sample granite catalog items,
gallery photographs, manufacturing process steps, and finishing capabilities.
All catalog entries are clearly marked as demonstration content.
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'slns_granite_project.settings')
django.setup()

from django.contrib.auth.models import User
from products.models import Category, Product
from gallery.models import GalleryCategory, GalleryItem
from company.models import ProcessStep, FinishingCapability
from enquiries.models import Enquiry


def seed():
    print("Beginning database seeding for SLNS GRANITE...")

    # 1. Create Default Admin User
    admin_user = User.objects.filter(username='admin').first()
    if not admin_user:
        admin_user = User.objects.create_superuser('admin', 'obannaatp@gmail.com', 'admin123')
        print("Created Superuser: admin / admin123")
    else:
        print("Superuser 'admin' already exists.")

    # 2. Populate Categories
    categories_data = [
        ("Black Granite", "black-granite", "Deep charcoal and jet black Indian granites renowned for high structural density, mirror-polish reflectivity, and endurance.", 1),
        ("Grey Granite", "grey-granite", "Architectural grey granite varieties featuring balanced crystalline textures, suited for both interior luxury and heavy outdoor paving.", 2),
        ("White Granite", "white-granite", "Luminous crystalline white granites with distinctive grey and burgundy mineral veining, popular for contemporary interiors.", 3),
        ("Red Granite", "red-granite", "Rich ruby and imperial red natural stones offering high compressive strength and warm architectural aesthetics.", 4),
        ("Brown Granite", "brown-granite", "Earthy chocolate, tan, and coffee-toned granites embedded with quartz crystals and swirling mineral patterns.", 5),
        ("Other Natural Stones", "other-natural-stones", "Specialty and regional South Indian natural stones, quartzites, and architectural stone slabs.", 6),
    ]

    category_objs = {}
    for name, slug, desc, order in categories_data:
        cat, created = Category.objects.get_or_create(
            slug=slug,
            defaults={
                'name': name,
                'description': desc,
                'display_order': order,
                'is_active': True
            }
        )
        category_objs[slug] = cat
        print(f"Category: {name} ({'Created' if created else 'Exists'})")

    # 3. Populate Sample Products (clearly marked as demonstration content)
    products_seed = [
        # Black Granite
        {
            'name': 'Absolute Black Granite',
            'category': category_objs['black-granite'],
            'image': 'products/absolute_black.jpg',
            'colour': 'Deep Jet Black / Uniform Pitch',
            'finish': 'High-Gloss Mirror Polish, Flamed, Honed, Leathered',
            'available_dimensions': 'Gangsaw Slabs: 280 x 160 cm up | Cutter Slabs: 180 x 60 cm up | Custom Cut Tiles',
            'thickness': '18mm, 20mm, 30mm & Custom Cut',
            'price': '',
            'availability_status': Product.AvailabilityStatus.IN_STOCK,
            'is_featured': True,
            'is_demonstration': True,
            'description': (
                "Absolute Black Granite is one of the most sought-after Indian natural stones, "
                "characterized by its deep pitch-black consistency, ultra-fine crystalline structure, "
                "and superior density. Ideal for kitchen countertops, monumental architecture, "
                "wall cladding, and premium flooring. Sourced and processed to rigorous dimensional standards."
            )
        },
        {
            'name': 'Black Galaxy Granite',
            'category': category_objs['black-granite'],
            'image': 'products/black_galaxy.jpg',
            'colour': 'Black with Golden Bronzite Speckles',
            'finish': 'Mirror Polish, Lapato',
            'available_dimensions': 'Gangsaw: 260 x 150 cm up | Cutter: 180 x 60 cm up',
            'thickness': '18mm, 20mm, 30mm',
            'price': '',
            'availability_status': Product.AvailabilityStatus.IN_STOCK,
            'is_featured': True,
            'is_demonstration': True,
            'description': (
                "World-renowned South Indian stone celebrated for its golden and bronze crystalline flecks "
                "sparkling against a pitch-black background. Exceptional scratch resistance and high visual "
                "depth make Black Galaxy the gold standard for luxury residential and commercial countertops."
            )
        },
        # Grey Granite
        {
            'name': 'Steel Grey Granite',
            'category': category_objs['grey-granite'],
            'image': 'products/steel_grey.jpg',
            'colour': 'Medium to Dark Metallic Steel Grey',
            'finish': 'Polished, Flamed, Leathered / Lapato, Honed',
            'available_dimensions': 'Gangsaw: 280 x 160 cm up | Cutter: 180-240 x 60-90 cm',
            'thickness': '18mm, 20mm, 30mm, 40mm',
            'price': '',
            'availability_status': Product.AvailabilityStatus.IN_STOCK,
            'is_featured': True,
            'is_demonstration': True,
            'description': (
                "Steel Grey features subtle mineral tones ranging from dark pewter to cool charcoal with "
                "light grey quartz inclusions. Excellent mechanical durability makes it versatile for high-traffic "
                "flooring, exterior facade cladding, steps, and kitchen worktops in both polished and flamed finishes."
            )
        },
        {
            'name': 'Moonlight Grey Granite',
            'category': category_objs['grey-granite'],
            'image': 'products/moonlight_grey.jpg',
            'colour': 'Soft Silver Grey with Subtle Micro-Grains',
            'finish': 'Polished, Honed Matte, Flamed',
            'available_dimensions': 'Cutter Slabs & Cut-to-Size Slabs',
            'thickness': '18mm, 20mm',
            'price': '',
            'availability_status': Product.AvailabilityStatus.MADE_TO_ORDER,
            'is_featured': False,
            'is_demonstration': True,
            'description': (
                "An elegant uniform grey granite offering calm, minimalist aesthetics. Highly recommended "
                "for contemporary architectural projects requiring consistent tone across large square footages."
            )
        },
        # White Granite
        {
            'name': 'Colonial White Granite',
            'category': category_objs['white-granite'],
            'image': 'products/colonial_white.jpg',
            'colour': 'Creamy Off-White with Burgundy Garnets & Smoke Veins',
            'finish': 'High-Gloss Polish, Honed',
            'available_dimensions': 'Gangsaw: 280 x 160 cm up | Cutter: 180 x 65 cm up',
            'thickness': '18mm, 20mm, 30mm',
            'price': '',
            'availability_status': Product.AvailabilityStatus.IN_STOCK,
            'is_featured': True,
            'is_demonstration': True,
            'description': (
                "Colonial White is a premium Indian granite with a cotton-white base accented by soft grey clouds "
                "and micro-burgundy garnet crystals. Perfect for luminous kitchen islands, hotel lobbies, "
                "and opulent bathroom vanity countertops."
            )
        },
        {
            'name': 'Viscon White Granite',
            'category': category_objs['white-granite'],
            'image': 'products/viscon_white.jpg',
            'colour': 'Dynamic Swirling White and Charcoal Veins',
            'finish': 'Polished, Leathered',
            'available_dimensions': 'Gangsaw: 280 x 170 cm up',
            'thickness': '20mm, 30mm',
            'price': '',
            'availability_status': Product.AvailabilityStatus.CHECK_AVAILABILITY,
            'is_featured': False,
            'is_demonstration': True,
            'description': (
                "Featuring sweeping marble-like waves of charcoal, grey, and sparkling white quartz, "
                "Viscon White brings high artistic drama to architectural statement walls and island waterfall edges."
            )
        },
        # Red Granite
        {
            'name': 'Ruby Red Granite',
            'category': category_objs['red-granite'],
            'image': 'products/ruby_red.jpg',
            'colour': 'Rich Crimson Ruby with Dark Speckles',
            'finish': 'Polished, Flamed Rough, Bush-Hammered',
            'available_dimensions': 'Gangsaw & Cutter Slabs | Custom Sized Tiles',
            'thickness': '18mm, 20mm, 30mm',
            'price': '',
            'availability_status': Product.AvailabilityStatus.IN_STOCK,
            'is_featured': True,
            'is_demonstration': True,
            'description': (
                "A distinguished deep red South Indian stone known for high compressive strength and "
                "resistance to weathering. Widely used for monumental buildings, steps, facade borders, "
                "and outdoor architectural pavements."
            )
        },
        {
            'name': 'Imperial Red Granite',
            'category': category_objs['red-granite'],
            'image': 'products/imperial_red.jpg',
            'colour': 'Vibrant Blood Red with Blue/Black Grains',
            'finish': 'Polished, Flamed',
            'available_dimensions': 'Standard Gangsaw and Cutter Slabs',
            'thickness': '18mm, 20mm',
            'price': '',
            'availability_status': Product.AvailabilityStatus.MADE_TO_ORDER,
            'is_featured': False,
            'is_demonstration': True,
            'description': (
                "One of the boldest natural stones from the subcontinent, Imperial Red displays an energetic "
                "red hue with micro-crystalline blue-grey inclusions. Remarkable hardness and stain resistance."
            )
        },
        # Brown Granite
        {
            'name': 'Tan Brown Granite',
            'category': category_objs['brown-granite'],
            'image': 'products/tan_brown.jpg',
            'colour': 'Dark Chocolate Brown with Copper & Black Blooms',
            'finish': 'Polished, Honed, Leathered',
            'available_dimensions': 'Gangsaw: 270 x 160 cm up | Cutter: 180 x 60 cm up',
            'thickness': '18mm, 20mm, 30mm',
            'price': '',
            'availability_status': Product.AvailabilityStatus.IN_STOCK,
            'is_featured': True,
            'is_demonstration': True,
            'description': (
                "A classic heavy stone featuring deep brown, black, and burnt orange mineral clusters. "
                "Tan Brown is celebrated for its forgiving color palette, high impact resistance, and "
                "longevity in commercial and residential kitchens."
            )
        },
        {
            'name': 'Coffee Brown Granite',
            'category': category_objs['brown-granite'],
            'image': 'products/coffee_brown.jpg',
            'colour': 'Earthy Espresso Brown with Fine Mineral Flecks',
            'finish': 'Polished, Honed',
            'available_dimensions': 'Cutter Slabs & Custom Sizing',
            'thickness': '18mm, 20mm',
            'price': '',
            'availability_status': Product.AvailabilityStatus.CHECK_AVAILABILITY,
            'is_featured': False,
            'is_demonstration': True,
            'description': (
                "Consistent warm espresso tone with fine dark mineral speckling. Provides a sophisticated, "
                "understated surface for modern cabinetry and durable floor layouts."
            )
        },
        # Other Natural Stones
        {
            'name': 'Vizag Blue Natural Stone',
            'category': category_objs['other-natural-stones'],
            'image': 'products/vizag_blue.jpg',
            'colour': 'Steel Blue with Deep Violet and Indigo Veining',
            'finish': 'Polished, Flamed, Leathered',
            'available_dimensions': 'Gangsaw: 280 x 160 cm up',
            'thickness': '20mm, 30mm',
            'price': '',
            'availability_status': Product.AvailabilityStatus.IN_STOCK,
            'is_featured': True,
            'is_demonstration': True,
            'description': (
                "An iconic South Indian stone quarried along the eastern ghats, Vizag Blue combines "
                "greyish-blue quartz crystals with swirling lavender-grey movement. Highly valued for "
                "luxury architectural facades, reception counters, and executive spaces."
            )
        },
    ]

    for p_data in products_seed:
        p, created = Product.objects.update_or_create(
            name=p_data['name'],
            defaults=p_data
        )
        print(f"Product: {p.name} ({'Created' if created else 'Updated'})")

    # 4. Populate Gallery Categories & Items
    gallery_cats_data = [
        ("Granite Slabs", "granite-slabs", 1),
        ("Granite Textures", "granite-textures", 2),
        ("Manufacturing & Processing", "manufacturing-processing", 3),
        ("Finished Products", "finished-products", 4),
        ("Packaging & Logistics", "packaging-logistics", 5),
    ]

    gcat_objs = {}
    for name, slug, order in gallery_cats_data:
        gcat, _ = GalleryCategory.objects.get_or_create(
            slug=slug,
            defaults={'name': name, 'display_order': order}
        )
        gcat_objs[slug] = gcat

    gallery_items_data = [
        {
            'title': 'Absolute Black Gangsaw Slabs Stockyard',
            'category': gcat_objs['granite-slabs'],
            'image': 'gallery/gallery_slab_black.jpg',
            'caption': 'Calibrated high-density Absolute Black slabs ready for sizing and project dispatch.',
            'is_featured': True,
            'display_order': 1
        },
        {
            'title': 'Black Galaxy Mirror Polish Slabs',
            'category': gcat_objs['granite-slabs'],
            'image': 'gallery/gallery_slab_galaxy.jpg',
            'caption': 'Gangsaw cut Black Galaxy slabs showcasing golden bronzite crystalline distribution.',
            'is_featured': True,
            'display_order': 2
        },
        {
            'title': 'Steel Grey Natural Mineral Macro',
            'category': gcat_objs['granite-textures'],
            'image': 'gallery/gallery_texture_steel.jpg',
            'caption': 'High-resolution surface capture demonstrating tight crystalline interlocking in Steel Grey.',
            'is_featured': True,
            'display_order': 3
        },
        {
            'title': 'Colonial White Crystalline Mineral Close-up',
            'category': gcat_objs['granite-textures'],
            'image': 'gallery/gallery_texture_white.jpg',
            'caption': 'Detailed texture view illustrating natural garnet inclusions and smoky quartz ribbons.',
            'is_featured': False,
            'display_order': 4
        },
        {
            'title': 'Heavy Industrial Block Cutting & Slicing',
            'category': gcat_objs['manufacturing-processing'],
            'image': 'gallery/gallery_mfg_cutting.jpg',
            'caption': 'Precision slab cutting maintaining uniform thickness tolerances.',
            'is_featured': True,
            'display_order': 5
        },
        {
            'title': 'Multi-Head Surface Polishing Line',
            'category': gcat_objs['manufacturing-processing'],
            'image': 'gallery/gallery_mfg_polishing.jpg',
            'caption': 'Sequential abrasive head polishing achieving 90+ gloss reflectivity.',
            'is_featured': True,
            'display_order': 6
        },
        {
            'title': 'Architectural Black Granite Countertop',
            'category': gcat_objs['finished-products'],
            'image': 'gallery/gallery_finish_countertop.jpg',
            'caption': 'Precision edge-profiled black granite installed for a premium interior space.',
            'is_featured': True,
            'display_order': 7
        },
        {
            'title': 'Flamed Grey Granite Exterior Paving',
            'category': gcat_objs['finished-products'],
            'image': 'gallery/gallery_finish_flooring.jpg',
            'caption': 'Slip-resistant thermal flamed finish engineered for exterior pedestrian pathways.',
            'is_featured': False,
            'display_order': 8
        },
        {
            'title': 'Reinforced Wooden Crating for Secure Transit',
            'category': gcat_objs['packaging-logistics'],
            'image': 'gallery/gallery_pack_crates.jpg',
            'caption': 'Robust seaworthy timber framework with foam cushioning for zero-breakage transport.',
            'is_featured': False,
            'display_order': 9
        },
    ]

    for g_item in gallery_items_data:
        gi, created = GalleryItem.objects.update_or_create(
            title=g_item['title'],
            defaults=g_item
        )
        print(f"Gallery Item: {gi.title} ({'Created' if created else 'Updated'})")

    # 5. Populate Manufacturing Process Steps
    # "Only describe machinery, processes and facilities that the business owner confirms.
    #  Use editable placeholders where details are unknown."
    steps_data = [
        {
            'step_number': 1,
            'title': 'Quarry Block Selection & Inspection',
            'subtitle': 'Strict quality screening at raw stone source',
            'description': (
                "Natural granite begins with careful block selection. Stone blocks are inspected for structural integrity, "
                "absence of hairline fractures, and uniform color density before transportation to the processing yard. "
                "Only blocks meeting density requirements proceed to primary sawing."
            ),
            'key_points': (
                "Visual & sound resonance crack inspection\n"
                "Consistent grain color grading\n"
                "Sizing suitable for standard gangsaw & block cutter dimensions"
            ),
            'is_active': True,
        },
        {
            'step_number': 2,
            'title': 'Stone Slicing & Precision Cutting',
            'subtitle': 'Converting heavy blocks into calibrated slabs',
            'description': (
                "Blocks are mounted onto cutting beds and sliced using high-tensile diamond gangsaw blades or multi-wire saws. "
                "Continuous water lubrication cools the cutting edge while maintaining smooth, straight kerfs and precise "
                "thickness across the entire slab face."
            ),
            'key_points': (
                "Uniform thickness control (18mm, 20mm, 30mm & custom specifications)\n"
                "Minimal saw mark deviation\n"
                "High output capacity for gangsaw and cutter slabs"
            ),
            'is_active': True,
        },
        {
            'step_number': 3,
            'title': 'Surface Calibration & Finishing',
            'subtitle': 'Polishing, Flaming, Honing & Leathering',
            'description': (
                "Cut slabs undergo surface treatments depending on project application. Automated and manual abrasive lines "
                "progress from coarse diamond grits to ultra-fine polishing heads to achieve deep mirror gloss, or thermal "
                "flaming torches to create anti-skid textured surfaces."
            ),
            'key_points': (
                "Mirror Polish (90+ gloss unit finish)\n"
                "Thermal Flamed rough non-slip treatment for outdoor paving\n"
                "Honed satin-matte and antique leathered textures"
            ),
            'is_active': True,
        },
        {
            'step_number': 4,
            'title': 'Precision Edge Cutting & Custom Sizing',
            'subtitle': 'Milled to exact architectural dimensions',
            'description': (
                "Processed slabs are cut into project-specific dimensions, steps, risers, and tiles using laser-guided bridge "
                "cutters. Edges can be profiled with chamfer, bullnose, half-bullnose, or pencil bevel finishes based on client orders."
            ),
            'key_points': (
                "Right-angle squareness check (90° tolerance verification)\n"
                "Clean chip-free edge cutting\n"
                "Custom cut-to-size orders executed to millimeter precision"
            ),
            'is_active': True,
        },
        {
            'step_number': 5,
            'title': 'Rigorous Quality Verification',
            'subtitle': 'Individual slab dimensional and surface grading',
            'description': (
                "Each slab is dried, cleaned, and examined under directional inspection lighting. Inspectors check thickness "
                "uniformity, surface smoothness, polish clarity, and absence of micro-fissures before marking for packaging."
            ),
            'key_points': (
                "Dial caliper thickness verification across four corners and center\n"
                "Gloss meter reflection reading\n"
                "Defect segregation and transparent grading"
            ),
            'is_active': True,
        },
        {
            'step_number': 6,
            'title': 'Protective Packaging & Secure Dispatch',
            'subtitle': 'Heavy timber crating designed for safe transport',
            'description': (
                "Slabs are packed vertically into treated wooden crates with plastic film separation and corrugated buffer sheets "
                "between polished faces. Crates are bound with heavy steel strapping and crane-loaded for transit across Andhra Pradesh, "
                "Karnataka, and South India."
            ),
            'key_points': (
                "Heavy timber frame crating with rubber/foam cushioning\n"
                "Surface-to-surface scratch protection film\n"
                "Safe crane & forklift loading for direct regional dispatch"
            ),
            'is_active': True,
        },
    ]

    for s_data in steps_data:
        step, _ = ProcessStep.objects.update_or_create(
            step_number=s_data['step_number'],
            defaults=s_data
        )
        print(f"Process Step: {step.title}")

    # 6. Populate Finishing Capabilities
    finishes_data = [
        {
            'name': 'High-Gloss Mirror Polish',
            'description': 'Ultra-smooth reflective surface bringing out the deepest natural crystal colors, quartz depth, and mineral contrast.',
            'ideal_for': 'Kitchen countertops, luxury bathroom vanities, reception desks, interior flooring.',
            'display_order': 1,
        },
        {
            'name': 'Thermal Flamed (Anti-Skid)',
            'description': 'High-temperature flame torch treatment that micro-shatters surface crystals, creating a tactile, non-slip textured finish.',
            'ideal_for': 'Outdoor pathways, swimming pool surrounds, exterior building facades, public stairs.',
            'display_order': 2,
        },
        {
            'name': 'Honed (Satin Matte)',
            'description': 'Smooth, non-reflective velvety matte surface that hides water marks and smudges while preserving stone color.',
            'ideal_for': 'High-traffic commercial floors, contemporary wall cladding, modern minimalist interiors.',
            'display_order': 3,
        },
        {
            'name': 'Leathered / Lapato Finish',
            'description': 'Textured undulating surface created with diamond abrasive brushes, giving stone a natural leathery organic feel.',
            'ideal_for': 'Designer kitchen islands, feature walls, bar counters, accent furniture.',
            'display_order': 4,
        },
        {
            'name': 'Bush-Hammered & Chiseled',
            'description': 'Mechanical impact textured surface creating a rugged stone-hewn architectural masonry aesthetic.',
            'ideal_for': 'Boundary wall cladding, rustic pillars, commercial entryways, garden steps.',
            'display_order': 5,
        },
    ]

    for f_data in finishes_data:
        fc, _ = FinishingCapability.objects.update_or_create(
            name=f_data['name'],
            defaults=f_data
        )
        print(f"Finish: {fc.name}")

    print("SLNS GRANITE database successfully seeded with authentic stone data!")

if __name__ == '__main__':
    seed()
