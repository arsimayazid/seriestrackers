from django.db.models.signals import post_migrate
from django.dispatch import receiver
from .models import Genre, Plateforme


@receiver(post_migrate)
def create_default_data(sender, **kwargs):
    if sender.name == 'series':
        genres = ['Drame', 'Science-Fiction', 'Comédie', 'Thriller', 'Action', 'Romance', 'Horreur', 'Documentaire']
        for nom in genres:
            Genre.objects.get_or_create(nom_genre=nom)
        
        plateformes = ['Netflix', 'Disney+', 'HBO Max', 'Amazon Prime Video', 'Apple TV+', 'Hulu', 'Paramount+']
        for nom in plateformes:
            Plateforme.objects.get_or_create(nom=nom)