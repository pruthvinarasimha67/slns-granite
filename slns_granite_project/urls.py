"""
URL configuration for slns_granite_project.
"""
from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from django.views.static import serve

# Customize Django Admin Header and Titles
admin.site.site_header = "SLNS GRANITE — Management Portal"
admin.site.site_title = "SLNS Granite Admin"
admin.site.index_title = "Granite Manufacturing & Enquiries Dashboard"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls', namespace='core')),
    path('', include('company.urls', namespace='company')),
    path('products/', include('products.urls', namespace='products')),
    path('gallery/', include('gallery.urls', namespace='gallery')),
    path('enquiries/', include('enquiries.urls', namespace='enquiries')),
]

# Serve media and static files
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
else:
    urlpatterns += [
        re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
    ]

# Custom Error Handlers
handler404 = 'core.views.custom_404_view'
handler500 = 'core.views.custom_500_view'
