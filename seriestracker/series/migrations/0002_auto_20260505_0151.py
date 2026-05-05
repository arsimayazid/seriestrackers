from django.db import migrations


def add_genres(apps, schema_editor):
    Genre = apps.get_model('series', 'Genre')
    genres = ['Drame', 'Science-Fiction', 'Comédie', 'Thriller', 'Action', 'Romance', 'Horreur', 'Documentaire']
    for nom in genres:
        Genre.objects.get_or_create(nom_genre=nom)


def add_plateformes(apps, schema_editor):
    Plateforme = apps.get_model('series', 'Plateforme')
    plateformes = ['Netflix', 'Disney+', 'HBO Max', 'Amazon Prime Video', 'Apple TV+', 'Hulu', 'Paramount+']
    for nom in plateformes:
        Plateforme.objects.get_or_create(nom=nom)


class Migration(migrations.Migration):
    dependencies = [
        ('series', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(add_genres),
        migrations.RunPython(add_plateformes),
    ]