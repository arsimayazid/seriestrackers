from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Catalogue principal (Toutes les séries)
    path('series/', views.toutes_series, name='toutes_series'),

    # Bibliothèque utilisateur
    path('mes-series/', views.serie_list, name='serie_list'),

    path('series/mes-series/', views.mes_series, name='mes_series'),
    path('series/<int:pk>/', views.serie_detail, name='serie_detail'),
    path('series/ajouter/', views.serie_create, name='serie_create'),
    path('series/<int:pk>/modifier/', views.serie_update, name='serie_update'),
    path('series/<int:pk>/supprimer/', views.serie_delete, name='serie_delete'),
    path('series/<int:pk>/progression/', views.progression_update, name='progression_update'),
    path('series/<int:pk>/evaluer/', views.evaluation_create, name='evaluation_create'),

    path('register/', views.register, name='register'),
]