# SLNS GRANITE — Production Cloud Deployment Guide

This guide explains how to host **SLNS GRANITE** on the internet so it is accessible 24/7 on any device (smartphones, tablets, and computers worldwide).

---

## Method 1: Deploy on Render.com (Recommended — Free Tier Available)

[Render](https://render.com) provides free web hosting for Python web services with automatic HTTPS/SSL and Git-based continuous deployment.

### Step-by-Step Instructions:

1. **Push your code to GitHub**:
   * Create a new repository on GitHub (e.g. `slns-granite`).
   * Push this project to your repository:
     ```bash
     git remote add origin https://github.com/YOUR_USERNAME/slns-granite.git
     git branch -M main
     git push -u origin main
     ```

2. **Sign up / Log in to Render**:
   * Visit [dashboard.render.com](https://dashboard.render.com/) and sign in with GitHub.

3. **Create a New Web Service**:
   * Click **New +** > **Web Service**.
   * Select your GitHub repository (`slns-granite`).

4. **Configure Settings**:
   * **Name**: `slns-granite`
   * **Region**: Oregon (US) or Singapore / Frankfurt (whichever is closest to your audience).
   * **Branch**: `main`
   * **Runtime**: `Python 3`
   * **Build Command**: `./build.sh`
   * **Start Command**: `gunicorn slns_granite_project.wsgi:application`
   * **Instance Type**: `Free`

5. **Set Environment Variables**:
   Under **Environment Variables**, add:
   * `DEBUG`: `False`
   * `SECRET_KEY`: *(Click Generate or paste a random string)*
   * `PYTHON_VERSION`: `3.11.9`

6. **Deploy**:
   * Click **Deploy Web Service**.
   * Render will automatically install dependencies, compress static assets with WhiteNoise, run migrations, and seed the stone catalogue.
   * Within 2–3 minutes, your site will be live at:
     👉 `https://slns-granite.onrender.com`

---

## Method 2: Deploy on Railway.app

[Railway](https://railway.app) automatically detects Python/Django projects using `Procfile`.

1. Go to [railway.app](https://railway.app/) and sign in with GitHub.
2. Click **New Project** > **Deploy from GitHub repo**.
3. Select `slns-granite`.
4. In the service settings, add environment variables:
   * `DEBUG`: `False`
   * `SECRET_KEY`: *(random secret string)*
5. Railway will automatically build and assign a public domain (e.g. `slns-granite.up.railway.app`).

---

## Method 3: Deploy on PythonAnywhere

1. Sign up at [pythonanywhere.com](https://www.pythonanywhere.com/).
2. Open a **Bash Console** and clone your repo or upload files:
   ```bash
   git clone https://github.com/YOUR_USERNAME/slns-granite.git
   cd "Slns granite"
   python3.11 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py collectstatic --noinput
   python seed_database.py
   ```
3. Go to the **Web** tab in PythonAnywhere:
   * Click **Add a new web app**.
   * Choose **Manual Configuration** with Python 3.11.
   * Set **Virtualenv path**: `/home/yourusername/Slns granite/venv`
   * In the **WSGI configuration file**, point to:
     ```python
     import os, sys
     path = '/home/yourusername/Slns granite'
     if path not in sys.path:
         sys.path.append(path)
     os.environ['DJANGO_SETTINGS_MODULE'] = 'slns_granite_project.settings'
     from django.core.wsgi import get_wsgi_application
     application = get_wsgi_application()
     ```
   * Set **Static files**:
     * URL: `/static/` -> Directory: `/home/yourusername/Slns granite/staticfiles/`
     * URL: `/media/` -> Directory: `/home/yourusername/Slns granite/media/`
   * Click **Reload** to make your site live.

---

## Method 4: Production Linux VPS (Ubuntu + Nginx + Gunicorn)

For dedicated server hosting with your own custom domain (e.g. `https://slnsgranite.com`):

### 1. Server Packages:
```bash
sudo apt update && sudo apt install -y python3-pip python3-venv nginx
```

### 2. Setup Project & Service:
Create a systemd service file `/etc/systemd/system/slns-granite.service`:
```ini
[Unit]
Description=Gunicorn daemon for SLNS Granite
After=network.target

[Service]
User=ubuntu
Group=www-data
WorkingDirectory=/var/www/slns-granite
ExecStart=/var/www/slns-granite/venv/bin/gunicorn --access-logfile - --workers 3 --bind unix:/run/slns_granite.sock slns_granite_project.wsgi:application

[Install]
WantedBy=multi-user.target
```

### 3. Nginx Reverse Proxy (`/etc/nginx/sites-available/slns-granite`):
```nginx
server {
    server_name slnsgranite.com www.slnsgranite.com;

    location = /favicon.ico { access_log off; log_not_found off; }
    location /static/ {
        alias /var/www/slns-granite/staticfiles/;
    }
    location /media/ {
        alias /var/www/slns-granite/media/;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/run/slns_granite.sock;
    }
}
```

### 4. Enable SSL with Let's Encrypt (Free):
```bash
sudo apt install -y certbot python3-certbot-nginx
sudo certbot --nginx -d slnsgranite.com -d www.slnsgranite.com
```

---

## Pre-Configured Files in this Project
* **`requirements.txt`**: Includes `Django`, `Pillow`, `gunicorn`, `whitenoise`, `dj-database-url`.
* **`Procfile`**: Pre-configured WSGI runner for cloud platforms.
* **`build.sh`**: Automatic asset compilation and database migration.
* **`render.yaml`**: One-click configuration for Render.com.
* **`slns_granite_project/settings.py`**: WhiteNoise enabled for ultra-fast static asset serving.
