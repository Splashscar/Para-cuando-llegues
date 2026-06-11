from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name = 'home'),
    path('carta-1', views.carta1, name='carta1' ),
    path('carta-2', views.carta2, name='carta2' ),
    path('carta-3', views.carta3, name='carta3' ),
    path('carta-4', views.carta4, name='carta4' ),
    path('carta-5', views.carta5, name='carta5' ),
    path('carta-6', views.carta6, name='carta6' ),

    path('libro/', views.libro, name='libro'),
]