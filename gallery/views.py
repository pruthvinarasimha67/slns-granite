from django.shortcuts import render
from .models import GalleryCategory, GalleryItem
from enquiries.forms import EnquiryForm


def gallery_view(request):
    """
    Visual gallery displaying granite slabs, surface textures, manufacturing processes,
    and completed architectural installations.
    """
    categories = GalleryCategory.objects.all().order_by('display_order', 'name')
    selected_slug = request.GET.get('category', '').strip()

    items = GalleryItem.objects.select_related('category').all()
    if selected_slug:
        items = items.filter(category__slug=selected_slug)

    context = {
        'categories': categories,
        'selected_slug': selected_slug,
        'items': items,
        'total_items': items.count(),
        'enquiry_form': EnquiryForm(),
    }
    return render(request, 'gallery/gallery.html', context)
