import urllib.parse
from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from django.conf import settings
from .models import Category, Product
from enquiries.forms import EnquiryForm


def catalogue_view(request):
    """
    Granite product catalogue with search, category filtering, and finish options.
    """
    categories = Category.objects.filter(is_active=True).order_by('display_order', 'name')
    products = Product.objects.select_related('category').all()

    # Search query
    query = request.GET.get('q', '').strip()
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(colour__icontains=query) |
            Q(finish__icontains=query) |
            Q(description__icontains=query) |
            Q(category__name__icontains=query)
        )

    # Category filter
    selected_category_slug = request.GET.get('category', '').strip()
    selected_category = None
    if selected_category_slug:
        selected_category = categories.filter(slug=selected_category_slug).first()
        if selected_category:
            products = products.filter(category=selected_category)

    # Finish filter
    finish_filter = request.GET.get('finish', '').strip()
    if finish_filter:
        products = products.filter(finish__icontains=finish_filter)

    # Thickness filter
    thickness_filter = request.GET.get('thickness', '').strip()
    if thickness_filter:
        products = products.filter(thickness__icontains=thickness_filter)

    # Ordering
    sort_by = request.GET.get('sort', 'featured')
    if sort_by == 'name_asc':
        products = products.order_by('name')
    elif sort_by == 'name_desc':
        products = products.order_by('-name')
    else:
        products = products.order_by('-is_featured', 'name')

    # Pagination: 9 products per page for balanced grid
    paginator = Paginator(products, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'categories': categories,
        'selected_category': selected_category,
        'selected_category_slug': selected_category_slug,
        'query': query,
        'finish_filter': finish_filter,
        'thickness_filter': thickness_filter,
        'sort_by': sort_by,
        'page_obj': page_obj,
        'total_products': products.count(),
        'enquiry_form': EnquiryForm(),
    }
    return render(request, 'products/catalogue.html', context)


def product_detail_view(request, slug):
    """
    Granite product detail page with high-res slab preview, technical specs,
    related products, and direct enquiry/WhatsApp actions.
    """
    product = get_object_or_404(Product.objects.select_related('category'), slug=slug)
    related_products = Product.objects.filter(
        category=product.category
    ).exclude(id=product.id)[:4]

    # Pre-fill enquiry form
    initial_data = {
        'product_interested': product.name,
    }
    enquiry_form = EnquiryForm(initial=initial_data)

    # Product-specific WhatsApp link
    business = settings.BUSINESS_DETAILS
    whatsapp_text = f"Hello SLNS Granite, I am inquiring about {product.name} ({product.colour}). Please share pricing and slab availability."
    product_whatsapp_url = f"https://wa.me/{business['WHATSAPP_NUMBER']}?text={urllib.parse.quote(whatsapp_text)}"

    context = {
        'product': product,
        'related_products': related_products,
        'enquiry_form': enquiry_form,
        'product_whatsapp_url': product_whatsapp_url,
    }
    return render(request, 'products/detail.html', context)
