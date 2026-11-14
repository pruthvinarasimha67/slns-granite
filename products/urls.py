from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.catalogue_view, name='catalogue'),
    path('<slug:slug>/', views.product_detail_view, name='detail'),
]
