# urls.py de tu aplicación (Recomendado)
from django.urls import path
from . import views

urlpatterns = [
    # Página de inicio
    path('', views.home, name='home'),

    # Formulario de contacto
    path('contactame/', views.contactame, name='contactame'),

    # Preguntas frecuentes
    path('preguntas-frecuentes/', views.fyq, name='fyq'),

    # Lista de Recetas (cambiado de 'open/' a 'recetas/')
    path('recetas/', views.open_list, name='open_list'),

    # Detalle de Receta (ejemplo: /recetas/mi-receta-de-pastel/)
    path('recetas/<slug:slug>/', views.open_detail, name='open_detail'),
]