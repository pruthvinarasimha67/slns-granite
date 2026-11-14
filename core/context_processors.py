import urllib.parse
from django.conf import settings

def business_context(request):
    """
    Expose verified business identity, contact details, and WhatsApp deep links
    across all templates.
    """
    business = settings.BUSINESS_DETAILS
    encoded_msg = urllib.parse.quote(business['WHATSAPP_DEFAULT_MSG'])
    whatsapp_url = f"https://wa.me/{business['WHATSAPP_NUMBER']}?text={encoded_msg}"
    
    return {
        'BUSINESS': business,
        'WHATSAPP_URL': whatsapp_url,
        'CURRENT_PATH': request.path,
    }
