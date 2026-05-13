from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('news/', views.news, name='news'),
    path('catalog/', views.catalog, name='catalog'),
    path('services/', views.services, name='services'),
    path('contact/', views.contact, name='contact'),
]
