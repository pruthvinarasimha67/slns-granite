# SLNS GRANITE — Business Website & Management System

> **"Built From Stone. Made To Last."**  
> Premium Granite Manufacturing & Supply in Anantapur, Andhra Pradesh, India.

A production-grade, full-stack business web platform built with **Python 3**, **Django 5**, and a **Dark Grey Industrial Luxury** frontend design. Engineered for high performance, mobile responsiveness, customer lead generation, and administrative stone inventory management.

---

## 1. Verified Business Details

| Detail | Information |
| :--- | :--- |
| **Business Name** | **SLNS GRANITE** |
| **Business Type** | Granite Manufacturing and Supply |
| **Location** | Anantapur, Andhra Pradesh, India |
| **Proprietor / Owner** | **M. OBanna** |
| **Phone / Call** | `+91 9959247718` (Click-to-call enabled) |
| **Email** | `obannaatp@gmail.com` |
| **WhatsApp Direct** | `+91 9959247718` |
| **Tagline** | *Built From Stone. Made To Last.* |
| **Brand Positioning** | Professional granite manufacturing and supply business offering quality natural stone products, gangsaw slabs, cut-to-size dimensions, and custom finishes. |

*Note: All catalogue items are clearly identified as demonstration content to showcase stone cutting and finishing capabilities until updated with live yard stock.*

---

## 2. Visual Identity & Design System

The website implements a **Dark Grey Industrial Luxury** architectural aesthetic:
- **Backgrounds**: Charcoal black & deep granite hues (`#0a0b0e`, `#0f1216`, `#15191f`, `#1b2028`)
- **Metallic Accents**: Industrial steel grey (`#828c9b`, `#373f50`)
- **Stone-Gold Highlights**: Natural stone-gold accents (`#d4af37`, `#e6c55c`, `#997a2e`)
- **Typography**: Clean white sans-serif (`Inter`) paired with architectural stone serif (`Cinzel`)
- **Slab Visuals**: High-resolution crystalline stone textures (Black Galaxy, Steel Grey, Absolute Black, Colonial White, Tan Brown, Ruby Red)
- **Micro-Interactions**: Smooth stone slab hover elevations, responsive filter pills, and instant image lightbox.

---

## 3. Project Architecture

The project is structured into 5 modular Django applications:

```text
Slns granite/
├── slns_granite_project/       # Core project configuration
│   ├── settings.py             # Security, DB, apps, static & media settings
│   ├── urls.py                 # Top-level routing, admin, static handlers
│   └── wsgi.py                 # WSGI entry point for production servers
├── core/                       # Home, About, Contact, SEO, Error handling
│   ├── context_processors.py   # Global business info & WhatsApp deep link
│   ├── views.py                # Home, Contact, robots.txt, dynamic sitemap.xml
│   ├── urls.py
│   └── tests.py                # 12 automated unit & integration tests
├── products/                   # Granite product catalogue & specifications
│   ├── models.py               # Category, Product (finishes, thickness, dims)
│   ├── views.py                # Catalogue filter, search, product detail
│   ├── admin.py                # Thumbnail previews, filters, fieldsets
│   └── urls.py
├── gallery/                    # Visual gallery & media showcase
│   ├── models.py               # GalleryCategory, GalleryItem
│   ├── views.py                # Filter tabs, lightbox integration
│   ├── admin.py                # Image preview, order, featured toggles
│   └── urls.py
├── company/                    # Manufacturing & company profile
│   ├── models.py               # ProcessStep (6 stages), FinishingCapability
│   ├── views.py                # Manufacturing workflow, About Us
│   ├── admin.py                # Admin content management
│   └── urls.py
├── enquiries/                  # Customer lead generation & tracking
│   ├── models.py               # Enquiry (name, phone, product, quantity, status)
│   ├── forms.py                # EnquiryForm with Honeypot anti-spam
│   ├── views.py                # AJAX & standard POST handling, IP tracking
│   ├── admin.py                # Status filters (New, In Progress, Closed), actions
│   └── urls.py
├── static/                     # Static styling, scripts, brand assets
│   ├── css/slns-style.css      # Dark industrial luxury CSS
│   ├── js/slns-main.js         # Lightbox, modal autofill, AJAX submissions
│   └── images/                 # Logo, hero backgrounds, banners
├── media/                      # Uploaded high-res granite slabs & gallery items
├── templates/                  # Modular HTML5 templates
│   ├── base.html               # Master layout, navbar, footer, modals
│   ├── core/                   # home.html, contact.html, 404.html, 500.html
│   ├── products/               # catalogue.html, detail.html
│   ├── gallery/                # gallery.html
│   └── company/                # manufacturing.html, about.html
├── generate_assets.py          # Procedural high-resolution stone texture generator
├── seed_database.py            # Comprehensive database populator & admin creator
├── requirements.txt            # Python dependencies
├── .env.example                # Environment configuration template
└── .env                        # Local environment variables
```

---

## 4. Key Features Implemented

### Dynamic Granite Product Catalogue
- Initial categories: **Black Granite**, **Grey Granite**, **White Granite**, **Red Granite**, **Brown Granite**, **Other Natural Stones**.
- Comprehensive stone attributes: Name, Category, Colour profile, Finishes (Polished, Flamed, Honed, Leathered, Lapato), Thickness (18mm, 20mm, 30mm, custom), Available dimensions, Availability status.
- Live search query + category filtering + finish filtering + thickness filtering + sort controls.
- "Request Price" button pre-fills the inquiry modal with the specific product name.
- Product detail pages with zoomable slab texture, related stones, and direct WhatsApp quote request.

### 6-Stage Dedicated Manufacturing Page
1. **Quarry Block Selection & Inspection** (Sound resonance, crack inspection)
2. **Stone Slicing & Precision Cutting** (Gangsaw & diamond wire cutting)
3. **Surface Calibration & Finishing** (Mirror Polish, Flamed anti-skid, Honed, Leathered)
4. **Precision Edge Cutting & Custom Sizing** (Laser bridge-saw right angle tolerance)
5. **Rigorous Quality Verification** (Caliper thickness measurement, gloss meter reading)
6. **Protective Packaging & Secure Dispatch** (Treated timber crating with transit cushioning)

### Visual Gallery & Lightbox
- High-definition slab photographs and close-up mineral macro views.
- Filter tabs: Granite Slabs, Granite Textures, Manufacturing, Finished Products, Packaging & Logistics.
- Fullscreen zoomable lightbox with caption overlays.

### Customer Enquiry System & Anti-Spam
- Fields: Customer Name, Phone Number, Email, Granite Product, Quantity/Area, Detailed Message.
- **Security & Spam Protection**: Invisible CSS honeypot field traps automated bots without annoying legitimate buyers with CAPTCHAs.
- Dual submission handling: Seamless AJAX submission with status alert, or standard POST fallback.
- Complete admin dashboard tracking: Mark leads as *New Lead*, *Contacted*, *Quotation / Discussion*, or *Order Confirmed / Closed*.

### Direct WhatsApp Integration
- Pre-filled WhatsApp deep-link configured for `919959247718`:
  > *"Hello SLNS Granite, I am interested in your granite products. Please share product details and pricing."*
- Floating persistent WhatsApp badge on every page for quick customer access.

### SEO & Technical Standards
- Mobile-responsive across desktop, laptop, tablet, and mobile screens.
- Validated OpenGraph, Twitter Card, and Schema.org `LocalBusiness` JSON-LD structured data.
- Automated `/robots.txt` and dynamic `/sitemap.xml` indexing all static pages and individual granite products.

---

## 5. Local Setup & Execution Guide

### Prerequisites
- Python 3.10+ (tested on Python 3.14)
- Git (optional)

### Step 1: Create Virtual Environment & Install Dependencies
```bash
# Navigate to the project directory
cd "Slns granite"

# Create a virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS / Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install required packages
pip install -r requirements.txt
```

### Step 2: Configure Environment Variables
Copy the `.env.example` file to `.env`:
```bash
cp .env.example .env
```
Ensure your `.env` contains:
```env
SECRET_KEY=django-insecure-slns-granite-anantapur-stone-luxury-key-2026
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1,testserver
BUSINESS_NAME="SLNS GRANITE"
BUSINESS_TAGLINE="Built From Stone. Made To Last."
BUSINESS_OWNER="M. OBanna"
BUSINESS_PHONE="+91 9959247718"
BUSINESS_WHATSAPP="919959247718"
BUSINESS_EMAIL="obannaatp@gmail.com"
BUSINESS_LOCATION="Anantapur, Andhra Pradesh, India"
```

### Step 3: Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 4: Generate High-Resolution Stone Textures & Seed Data
```bash
# Generates realistic granite textures and gallery visuals
python generate_assets.py

# Populates categories, products, gallery items, process steps, and default superuser
python seed_database.py
```

### Step 5: Run Automated Test Suite
```bash
python manage.py test
```
*All 12 automated unit and integration tests will execute and pass with `OK`.*

### Step 6: Start the Development Server
```bash
python manage.py runserver 127.0.0.1:8000
```
Open your browser and navigate to:
- **Public Website**: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- **Products Catalogue**: [http://127.0.0.1:8000/products/](http://127.0.0.1:8000/products/)
- **Manufacturing Process**: [http://127.0.0.1:8000/manufacturing/](http://127.0.0.1:8000/manufacturing/)
- **Visual Gallery**: [http://127.0.0.1:8000/gallery/](http://127.0.0.1:8000/gallery/)
- **About Us**: [http://127.0.0.1:8000/about/](http://127.0.0.1:8000/about/)
- **Contact & Enquiries**: [http://127.0.0.1:8000/contact/](http://127.0.0.1:8000/contact/)
- **Django Admin Portal**: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## 6. Administrative Management Portal

The Django Admin has been customized as the **SLNS GRANITE Management Portal**:
- **Default Superuser Username**: `admin`
- **Default Superuser Password**: `admin123`
*(Change the default password immediately in production settings).*

### To Create an Additional Superuser:
```bash
python manage.py createsuperuser
```
Follow the interactive prompts to enter your username, email, and password.

---

## 7. Production Deployment Instructions

For deploying SLNS GRANITE on a Linux production server (Ubuntu 22.04 / 24.04 LTS, AWS EC2, DigitalOcean Droplet, Linode):

### 1. Update Environment for Production
In your production `.env`:
```env
DEBUG=False
SECRET_KEY=generate-a-strong-random-50-character-secret-key
ALLOWED_HOSTS=slnsgranite.com,www.slnsgranite.com,your-server-ip
DATABASE_URL=postgresql://slns_user:your_password@localhost:5432/slns_granite_db
```

### 2. Collect Static Files
```bash
python manage.py collectstatic --noinput
```

### 3. Gunicorn Systemd Service
Create `/etc/systemd/system/slns_granite.service`:
```ini
[Unit]
Description=Gunicorn daemon for SLNS GRANITE
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/slns_granite
ExecStart=/var/www/slns_granite/venv/bin/gunicorn \
          --access-logfile - \
          --workers 3 \
          --bind unix:/run/slns_granite.sock \
          slns_granite_project.wsgi:application

[Install]
WantedBy=multi-user.target
```
Enable and start the service:
```bash
sudo systemctl daemon-reload
sudo systemctl start slns_granite
sudo systemctl enable slns_granite
```

### 4. Nginx Reverse Proxy Configuration
Create `/etc/nginx/sites-available/slns_granite`:
```nginx
server {
    server_name slnsgranite.com www.slnsgranite.com;

    client_max_body_size 25M;

    location = /favicon.ico { access_log off; log_not_found off; }

    location /static/ {
        alias /var/www/slns_granite/staticfiles/;
        expires 30d;
        add_header Cache-Control "public, no-transform";
    }

    location /media/ {
        alias /var/www/slns_granite/media/;
        expires 30d;
        add_header Cache-Control "public, no-transform";
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/run/slns_granite.sock;
    }
}
```
Enable site & reload Nginx:
```bash
sudo ln -s /etc/nginx/sites-available/slns_granite /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### 5. SSL Certificate via Let's Encrypt
```bash
sudo certbot --nginx -d slnsgranite.com -d www.slnsgranite.com
```

---

## 8. License & Ownership
Designed and implemented for **SLNS GRANITE** (M. OBanna, Anantapur, Andhra Pradesh). All rights reserved.
