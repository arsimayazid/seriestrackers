from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Avg, Q
from django.contrib.auth.forms import UserCreationForm
from .models import Serie, Genre, Plateforme, Progression, Evaluation
from .forms import SerieForm, ProgressionForm, EvaluationForm, RechercheForm
from django.contrib.auth.decorators import login_required


def is_admin(user):
    return user.is_staff or user.is_superuser


def home(request):
    series = Serie.objects.all()[:6]
    top_series = Serie.objects.order_by('-note')[:5]
    return render(request, 'series/home.html', {
        'series': series,
        'top_series': top_series
    })


def serie_list(request):
    query = request.GET.get('q')
    note_min = request.GET.get('note_min')
    genre = request.GET.get('genre')

    series = Serie.objects.all()

    # 🔍 Search
    if query:
        series = series.filter(
            Q(titre__icontains=query) |
            Q(description__icontains=query)
        )

    # ⭐ Note
    if note_min:
        series = series.filter(note__gte=note_min)

    # 🎬 Genre
    if genre:
        series = series.filter(genre_id=genre)

    # ✅ FIX PROGRESSION HERE
    if request.user.is_authenticated:
        for serie in series:
            serie.user_progression = serie.progressions.filter(
                utilisateur=request.user
            ).first()
    else:
        for serie in series:
            serie.user_progression = None

    return render(request, 'series/serie_list.html', {
        'series': series,
        'genres': Genre.objects.all()
    })


def serie_detail(request, pk):
    serie = get_object_or_404(Serie, pk=pk)
    progression = None
    evaluation_utilisateur = None
    
    if request.user.is_authenticated:
        progression = Progression.objects.filter(utilisateur=request.user, serie=serie).first()
        evaluation_utilisateur = Evaluation.objects.filter(utilisateur=request.user, serie=serie).first()
    
    evaluations = serie.evaluations.all()[:10]
    moyenne_evaluations = serie.evaluations.aggregate(Avg('note'))['note__avg']
    
    return render(request, 'series/serie_detail.html', {
        'serie': serie,
        'progression': progression,
        'evaluation_utilisateur': evaluation_utilisateur,
        'evaluations': evaluations,
        'moyenne_evaluations': moyenne_evaluations
    })


@user_passes_test(is_admin)
def serie_create(request):
    if request.method == 'POST':
        form = SerieForm(request.POST, request.FILES)  # FILES pour l'image
        if form.is_valid():
            form.save()
            messages.success(request, 'Série ajoutée avec succès!')
            return redirect('serie_list')
    else:
        form = SerieForm()
    return render(request, 'series/serie_form.html', {'form': form, 'titre': 'Ajouter une série'})


@user_passes_test(is_admin)
def serie_update(request, pk):
    serie = get_object_or_404(Serie, pk=pk)
    if request.method == 'POST':
        form = SerieForm(request.POST, request.FILES, instance=serie)  # FILES pour l'image
        if form.is_valid():
            form.save()
            messages.success(request, 'Série mise à jour!')
            return redirect('serie_detail', pk=pk)
    else:
        form = SerieForm(instance=serie)
    return render(request, 'series/serie_form.html', {'form': form, 'titre': 'Modifier la série'})


@user_passes_test(is_admin)
def serie_delete(request, pk):
    serie = get_object_or_404(Serie, pk=pk)
    if request.method == 'POST':
        serie.delete()
        messages.success(request, 'Série supprimée!')
        return redirect('serie_list')
    return render(request, 'series/serie_confirm_delete.html', {'serie': serie})


@login_required
def progression_update(request, pk):
    serie = get_object_or_404(Serie, pk=pk)
    progression, created = Progression.objects.get_or_create(
        utilisateur=request.user,
        serie=serie,
        defaults={'saison_actuelle': 1, 'episode_actuel': 1}
    )
    
    if request.method == 'POST':
        form = ProgressionForm(request.POST, instance=progression)
        if form.is_valid():
            form.save()
            messages.success(request, 'Progression mise à jour!')
            return redirect('serie_detail', pk=pk)
    else:
        form = ProgressionForm(instance=progression)
    
    return render(request, 'series/progression_form.html', {
        'form': form,
        'serie': serie
    })


@login_required
def evaluation_create(request, pk):
    serie = get_object_or_404(Serie, pk=pk)
    evaluation, created = Evaluation.objects.get_or_create(
        utilisateur=request.user,
        serie=serie,
        defaults={'note': 5}
    )
    
    if request.method == 'POST':
        form = EvaluationForm(request.POST, instance=evaluation)
        if form.is_valid():
            form.save()
            messages.success(request, 'Évaluation enregistrée!')
            return redirect('serie_detail', pk=pk)
    else:
        form = EvaluationForm(instance=evaluation)
    
    return render(request, 'series/evaluation_form.html', {
        'form': form,
        'serie': serie
    })


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Compte créé avec succès!')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


# Vue "Mes Séries" - Séries suivies par l'utilisateur
@login_required
def mes_series(request):
    # Séries que l'utilisateur suit (a une progression)
    series_suivies = Serie.objects.filter(
        progressions__utilisateur=request.user
    ).distinct()
    
    # Séries évaluées par l'utilisateur
    series_evaluees = Serie.objects.filter(
        evaluations__utilisateur=request.user
    ).distinct()
    
    return render(request, 'series/mes_series.html', {
        'series_suivies': series_suivies,
        'series_evaluees': series_evaluees,
    })



def toutes_series(request):
    series = Serie.objects.all().order_by('-date_ajout')

    q = request.GET.get('q')
    note_min = request.GET.get('note_min')
    genre_id = request.GET.get('genre')

    if q:
        series = series.filter(titre__icontains=q)
    if note_min:
        series = series.filter(note__gte=note_min)
    if genre_id:
        series = series.filter(genre_id=genre_id)

    return render(request, 'series/serie_list.html', {
        'series': series,
    })