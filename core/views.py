from django.shortcuts import render
from django.http import HttpResponse
from django.urls import reverse
from products.models import Product, Category
from gallery.models import GalleryItem
from company.models import ProcessStep
from enquiries.forms import EnquiryForm


def home_view(request):
    """
    Cinematic homepage for SLNS GRANITE.
    Dark grey industrial luxury showcase, featured collections,
    manufacturing capabilities, quality commitment, and enquiry actions.
    """
    featured_products = Product.objects.filter(is_featured=True).select_related('category')[:6]
    categories = Category.objects.filter(is_active=True).order_by('display_order', 'name')[:6]
    process_steps = ProcessStep.objects.filter(is_active=True).order_by('step_number')[:4]
    gallery_preview = GalleryItem.objects.filter(is_featured=True).select_related('category')[:6]

    context = {
        'featured_products': featured_products,
        'categories': categories,
        'process_steps': process_steps,
        'gallery_preview': gallery_preview,
        'enquiry_form': EnquiryForm(),
    }
    return render(request, 'core/home.html', context)


def contact_view(request):
    """
    Dedicated contact & lead generation page with click-to-call, WhatsApp,
    email, physical location in Anantapur, and direct enquiry submission form.
    """
    context = {
        'enquiry_form': EnquiryForm(),
    }
    return render(request, 'core/contact.html', context)


def robots_txt_view(request):
    """
    Serve SEO-compliant robots.txt.
    """
    host = request.build_absolute_uri('/')[:-1]
    content = f"""User-agent: *
Allow: /
Disallow: /admin/
Disallow: /enquiries/submit/

Sitemap: {host}/sitemap.xml
"""
    return HttpResponse(content, content_type="text/plain")


def sitemap_xml_view(request):
    """
    Dynamic XML sitemap indexing all public pages, categories, and granite products.
    """
    host = request.build_absolute_uri('/')[:-1]
    
    # Static top-level pages
    static_urls = [
        {'loc': host + reverse('core:home'), 'priority': '1.0', 'changefreq': 'weekly'},
        {'loc': host + reverse('company:about'), 'priority': '0.8', 'changefreq': 'monthly'},
        {'loc': host + reverse('products:catalogue'), 'priority': '0.9', 'changefreq': 'weekly'},
        {'loc': host + reverse('company:manufacturing'), 'priority': '0.8', 'changefreq': 'monthly'},
        {'loc': host + reverse('gallery:list'), 'priority': '0.8', 'changefreq': 'weekly'},
        {'loc': host + reverse('core:contact'), 'priority': '0.9', 'changefreq': 'monthly'},
    ]

    # Dynamic product pages
    product_urls = []
    for prod in Product.objects.all():
        product_urls.append({
            'loc': host + prod.get_absolute_url(),
            'priority': '0.8',
            'changefreq': 'weekly',
            'lastmod': prod.updated_at.strftime('%Y-%m-%d')
        })

    xml_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    ]
    
    for item in static_urls:
        xml_lines.append('  <url>')
        xml_lines.append(f'    <loc>{item["loc"]}</loc>')
        xml_lines.append(f'    <changefreq>{item["changefreq"]}</changefreq>')
        xml_lines.append(f'    <priority>{item["priority"]}</priority>')
        xml_lines.append('  </url>')

    for item in product_urls:
        xml_lines.append('  <url>')
        xml_lines.append(f'    <loc>{item["loc"]}</loc>')
        xml_lines.append(f'    <lastmod>{item["lastmod"]}</lastmod>')
        xml_lines.append(f'    <changefreq>{item["changefreq"]}</changefreq>')
        xml_lines.append(f'    <priority>{item["priority"]}</priority>')
        xml_lines.append('  </url>')

    xml_lines.append('</urlset>')
    return HttpResponse("\n".join(xml_lines), content_type="application/xml")


def custom_404_view(request, exception=None):
    return render(request, 'core/404.html', status=404)


def custom_500_view(request):
    return render(request, 'core/500.html', status=500)
