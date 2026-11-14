from django.shortcuts import render
from .models import ProcessStep, FinishingCapability
from enquiries.forms import EnquiryForm


def manufacturing_view(request):
    """
    Dedicated manufacturing page detailing stone processing, cutting, surface finishes,
    quality control, and packaging standards.
    """
    steps = ProcessStep.objects.filter(is_active=True).order_by('step_number')
    finishes = FinishingCapability.objects.filter(is_active=True).order_by('display_order', 'name')

    context = {
        'steps': steps,
        'finishes': finishes,
        'enquiry_form': EnquiryForm(),
    }
    return render(request, 'company/manufacturing.html', context)


def about_view(request):
    """
    About Us page presenting SLNS Granite's background, leadership under M. OBanna,
    stone processing focus, quality commitment, and Anantapur location.
    """
    finishes = FinishingCapability.objects.filter(is_active=True)[:4]
    context = {
        'finishes': finishes,
        'enquiry_form': EnquiryForm(),
    }
    return render(request, 'company/about.html', context)
