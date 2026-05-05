from django.contrib import admin
from .models import Serie, Genre, Plateforme, Progression, Evaluation


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ['nom_genre']
    search_fields = ['nom_genre']


@admin.register(Plateforme)
class PlateformeAdmin(admin.ModelAdmin):
    list_display = ['nom']
    search_fields = ['nom']


@admin.register(Serie)
class SerieAdmin(admin.ModelAdmin):
    list_display = ['titre', 'nb_saisons', 'nb_episodes', 'note', 'genre', 'get_plateformes']
    list_filter = ['genre', 'plateformes', 'date_ajout']
    search_fields = ['titre', 'titre_original']
    list_editable = ['note']
    ordering = ['-date_ajout']
    filter_horizontal = ['plateformes']  # Widget multichoix dans l'admin

    def get_plateformes(self, obj):
        return ", ".join([p.nom for p in obj.plateformes.all()])
    get_plateformes.short_description = 'Plateformes'


@admin.register(Progression)
class ProgressionAdmin(admin.ModelAdmin):
    list_display = ['utilisateur', 'serie', 'saison_actuelle', 'episode_actuel', 'terminee']
    list_filter = ['terminee']
    search_fields = ['utilisateur__username', 'serie__titre']


@admin.register(Evaluation)
class EvaluationAdmin(admin.ModelAdmin):
    list_display = ['utilisateur', 'serie', 'note', 'date_evaluation']
    list_filter = ['note', 'date_evaluation']
    search_fields = ['utilisateur__username', 'serie__titre']