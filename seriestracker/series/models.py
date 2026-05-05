from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class Genre(models.Model):
    nom_genre = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nom_genre

    class Meta:
        verbose_name = "Genre"
        verbose_name_plural = "Genres"


class Plateforme(models.Model):
    nom = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = "Plateforme"
        verbose_name_plural = "Plateformes"


class Serie(models.Model):
    titre = models.CharField(max_length=200)
    titre_original = models.CharField(max_length=200, blank=True)

    # 🎬 Année de sortie
    annee_sortie = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name="Année de sortie"
    )

    description = models.TextField(blank=True)
    nb_saisons = models.PositiveIntegerField(default=1)
    nb_episodes = models.PositiveIntegerField(default=1)

    note = models.DecimalField(
        max_digits=3,
        decimal_places=1,
        validators=[MinValueValidator(0), MaxValueValidator(10)],
        null=True,
        blank=True
    )

    genre = models.ForeignKey(
        Genre,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    plateformes = models.ManyToManyField(
        Plateforme,
        blank=True,
        related_name='series'
    )

    image = models.ImageField(
        upload_to='series_images/',
        blank=True,
        null=True
    )

    date_ajout = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titre} ({self.annee_sortie})" if self.annee_sortie else self.titre

    class Meta:
        verbose_name = "Série"
        verbose_name_plural = "Séries"
        ordering = ['-date_ajout']


class Progression(models.Model):
    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE)
    serie = models.ForeignKey(Serie, on_delete=models.CASCADE, related_name='progressions')

    saison_actuelle = models.PositiveIntegerField(default=1)
    episode_actuel = models.PositiveIntegerField(default=1)
    terminee = models.BooleanField(default=False)

    date_mise_a_jour = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.utilisateur.username} - {self.serie.titre} (S{self.saison_actuelle}E{self.episode_actuel})"

    class Meta:
        verbose_name = "Progression"
        verbose_name_plural = "Progressions"
        unique_together = ['utilisateur', 'serie']


class Evaluation(models.Model):
    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE)
    serie = models.ForeignKey(Serie, on_delete=models.CASCADE, related_name='evaluations')

    note = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )

    commentaire = models.TextField(blank=True)
    date_evaluation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.utilisateur.username} - {self.serie.titre}: {self.note}/10"

    class Meta:
        verbose_name = "Évaluation"
        verbose_name_plural = "Évaluations"
        unique_together = ['utilisateur', 'serie']