from django.urls import path
from . import views

app_name = 'company'

urlpatterns = [
    path('manufacturing/', views.manufacturing_view, name='manufacturing'),
    path('about/', views.about_view, name='about'),
]
