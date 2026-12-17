from django.test import TestCase, Client
from django.urls import reverse
from products.models import Category, Product
from gallery.models import GalleryCategory, GalleryItem
from company.models import ProcessStep, FinishingCapability
from enquiries.models import Enquiry


class SLNSGraniteTests(TestCase):
    def setUp(self):
        self.client = Client()

        # Category
        self.category = Category.objects.create(
            name="Black Granite",
            slug="black-granite",
            description="Deep black granite stones",
            display_order=1
        )

        # Product
        self.product = Product.objects.create(
            name="Absolute Black Granite",
            slug="absolute-black-granite",
            category=self.category,
            colour="Deep Jet Black",
            finish="Polished, Flamed",
            available_dimensions="280 x 160 cm",
            thickness="18mm, 20mm",
            description="Premium black granite slab",
            is_featured=True,
            is_demonstration=True
        )

        # Gallery
        self.gallery_cat = GalleryCategory.objects.create(
            name="Granite Slabs",
            slug="granite-slabs",
            display_order=1
        )
        self.gallery_item = GalleryItem.objects.create(
            title="Polished Slabs in Yard",
            category=self.gallery_cat,
            caption="High density slabs",
            is_featured=True
        )

        # Process step
        self.process_step = ProcessStep.objects.create(
            step_number=1,
            title="Quarry Block Selection",
            subtitle="Raw stone inspection",
            description="Selecting dense blocks",
            key_points="Testing sound resonance\nCrack detection",
            is_active=True
        )

        # Finishing
        self.finish = FinishingCapability.objects.create(
            name="High-Gloss Mirror Polish",
            description="Reflective smooth surface",
            ideal_for="Countertops",
            display_order=1,
            is_active=True
        )

    def test_homepage_loads(self):
        response = self.client.get(reverse('core:home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "SLNS GRANITE")
        html_lower = response.content.decode().lower()
        self.assertIn("built from stone", html_lower)
        self.assertIn("made to last", html_lower)
        self.assertContains(response, "M. OBanna")
        self.assertContains(response, "+91 9959247718")
        self.assertContains(response, "Absolute Black Granite")

    def test_about_page_loads(self):
        response = self.client.get(reverse('company:about'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "About SLNS GRANITE")
        self.assertContains(response, "M. OBanna")
        self.assertContains(response, "Anantapur, Andhra Pradesh")

    def test_products_catalogue_loads(self):
        response = self.client.get(reverse('products:catalogue'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Absolute Black Granite")
        self.assertContains(response, "Black Granite")

    def test_product_detail_page_loads(self):
        response = self.client.get(reverse('products:detail', kwargs={'slug': self.product.slug}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Absolute Black Granite")
        self.assertContains(response, "Deep Jet Black")
        self.assertContains(response, "Technical Specifications")

    def test_manufacturing_page_loads(self):
        response = self.client.get(reverse('company:manufacturing'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Granite Manufacturing & Processing")
        self.assertContains(response, "Quarry Block Selection")
        self.assertContains(response, "High-Gloss Mirror Polish")

    def test_gallery_page_loads(self):
        response = self.client.get(reverse('gallery:list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Natural Granite Visual Gallery")
        self.assertContains(response, "Polished Slabs in Yard")

    def test_contact_page_loads(self):
        response = self.client.get(reverse('core:contact'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Contact SLNS GRANITE")
        self.assertContains(response, "M. OBanna")
        self.assertContains(response, "obannaatp@gmail.com")
        self.assertContains(response, "+91 9959247718")

    def test_robots_and_sitemap(self):
        robots_res = self.client.get(reverse('core:robots_txt'))
        self.assertEqual(robots_res.status_code, 200)
        self.assertIn("Sitemap:", robots_res.content.decode())

        sitemap_res = self.client.get(reverse('core:sitemap_xml'))
        self.assertEqual(sitemap_res.status_code, 200)
        self.assertIn("urlset", sitemap_res.content.decode())
        self.assertIn(self.product.slug, sitemap_res.content.decode())

    def test_enquiry_form_submission_success(self):
        form_data = {
            'name': 'Suresh Reddy',
            'phone': '+91 9848012345',
            'email': 'suresh@example.com',
            'product_interested': 'Absolute Black Granite',
            'quantity': '1200 sq ft',
            'message': 'Need 20mm mirror polished slabs delivered to Anantapur town.',
            'website_hp': '',  # Clean honeypot
        }
        response = self.client.post(reverse('enquiries:submit'), data=form_data)
        # Should redirect after standard POST
        self.assertEqual(response.status_code, 302)
        
        # Verify saved in database
        enquiry = Enquiry.objects.filter(phone='+91 9848012345').first()
        self.assertIsNotNone(enquiry)
        self.assertEqual(enquiry.name, 'Suresh Reddy')
        self.assertEqual(enquiry.status, Enquiry.EnquiryStatus.NEW)

    def test_enquiry_form_ajax_submission(self):
        form_data = {
            'name': 'Kavitha Infra',
            'phone': '+91 9440112233',
            'email': 'kavitha@infra.com',
            'product_interested': 'Steel Grey Granite',
            'quantity': '5000 sq ft flamed',
            'message': 'Commercial project in Bengaluru corridor.',
            'website_hp': '',
        }
        response = self.client.post(
            reverse('enquiries:submit'),
            data=form_data,
            headers={'x-requested-with': 'XMLHttpRequest'}
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['status'], 'success')

    def test_enquiry_spam_honeypot_rejection(self):
        form_data = {
            'name': 'Bot Spammer',
            'phone': '+91 9848099999',
            'email': 'bot@spam.com',
            'product_interested': 'Test',
            'quantity': '100',
            'message': 'Buy cheap crypto now',
            'website_hp': 'http://spam-link.com',  # Filled honeypot
        }
        response = self.client.post(
            reverse('enquiries:submit'),
            data=form_data,
            headers={'x-requested-with': 'XMLHttpRequest'}
        )
        self.assertEqual(response.status_code, 400)
        self.assertFalse(Enquiry.objects.filter(email='bot@spam.com').exists())

    def test_whatsapp_prefilled_message(self):
        response = self.client.get(reverse('core:home'))
        self.assertContains(response, "https://wa.me/919959247718?text=")
        self.assertContains(response, "Hello%20SLNS%20Granite")
