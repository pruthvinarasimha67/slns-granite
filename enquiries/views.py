from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .forms import EnquiryForm


def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0].strip()
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


def submit_enquiry(request):
    """
    Handle customer enquiries from homepage, contact page, and product modals.
    Supports both traditional POST and AJAX asynchronous submissions.
    """
    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        is_ajax = request.headers.get('x-requested-with') == 'XMLHttpRequest'

        if form.is_valid():
            enquiry = form.save(commit=False)
            enquiry.ip_address = get_client_ip(request)
            enquiry.save()

            success_msg = f"Thank you, {enquiry.name}! Your enquiry for SLNS Granite has been received. Our team will contact you shortly."
            
            if is_ajax:
                return JsonResponse({
                    'status': 'success',
                    'message': success_msg,
                    'enquiry_id': enquiry.id,
                })

            messages.success(request, success_msg)
            return redirect(request.POST.get('next', 'core:contact'))
        else:
            errors_str = " ".join([f"{field}: {', '.join(errs)}" for field, errs in form.errors.items()])
            error_msg = f"There was an issue with your enquiry: {errors_str}"

            if is_ajax:
                return JsonResponse({
                    'status': 'error',
                    'message': error_msg,
                    'errors': form.errors,
                }, status=400)

            messages.error(request, error_msg)
            return redirect(request.POST.get('next', 'core:contact'))

    return redirect('core:contact')
