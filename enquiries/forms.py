import re
from django import forms
from .models import Enquiry


class EnquiryForm(forms.ModelForm):
    # Honeypot field to catch automated spam bots (hidden with CSS)
    website_hp = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'autocomplete': 'off',
            'tabindex': '-1',
            'style': 'display:none !important;',
            'aria-hidden': 'true',
        })
    )

    class Meta:
        model = Enquiry
        fields = ['name', 'phone', 'email', 'product_interested', 'quantity', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control form-control-dark',
                'placeholder': 'Your Full Name / Company Name',
                'required': True,
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control form-control-dark',
                'placeholder': 'Phone / WhatsApp Number (+91 ...)',
                'required': True,
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control form-control-dark',
                'placeholder': 'Email Address (e.g. name@example.com)',
            }),
            'product_interested': forms.TextInput(attrs={
                'class': 'form-control form-control-dark',
                'placeholder': 'Granite Variety (e.g. Absolute Black, Steel Grey)',
            }),
            'quantity': forms.TextInput(attrs={
                'class': 'form-control form-control-dark',
                'placeholder': 'Approximate Quantity / Sq. Ft. (e.g. 800 sq ft)',
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control form-control-dark',
                'rows': 4,
                'placeholder': 'Specify slab thickness (e.g. 18mm/20mm), finish type, project location in AP/Karnataka or delivery requirements...',
                'required': True,
            }),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()
        # Ensure phone has digits and reasonable length
        digits = re.sub(r'\D', '', phone)
        if len(digits) < 8:
            raise forms.ValidationError("Please provide a valid contact phone number with at least 8 digits.")
        return phone

    def clean(self):
        cleaned_data = super().clean()
        # Honeypot validation: if filled, quietly reject bot
        if cleaned_data.get('website_hp'):
            raise forms.ValidationError("Spam submission detected.")
        return cleaned_data
