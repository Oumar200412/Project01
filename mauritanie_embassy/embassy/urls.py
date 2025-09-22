from django.urls import path
from . import views


urlpatterns = [
    path('index/', views.index, name='index'),
    path('home/', views.home, name='home'),
    path('service/', views.service, name='service'),
    path('gallery/', views.gallery, name='gallery'),
    path('', views.accueil, name='accueil'),
    path('visa/', views.visa, name='visa'),
    path('passport/', views.passport, name='passport'),
    path('consular/', views.consular, name='consular'),
    
     
]
