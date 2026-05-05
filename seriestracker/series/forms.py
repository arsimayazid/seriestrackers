from django import forms
from .models import Serie, Progression, Evaluation, Plateforme
from .widgets import PlateformeCheckboxWidget


class SerieForm(forms.ModelForm):
    class Meta:
        model = Serie
        fields = '__all__'

        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control'}),
            'titre_original': forms.TextInput(attrs={'class': 'form-control'}),
            'annee_sortie': forms.NumberInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'nb_saisons': forms.NumberInput(attrs={'class': 'form-control'}),
            'nb_episodes': forms.NumberInput(attrs={'class': 'form-control'}),
            'note': forms.NumberInput(attrs={'class': 'form-control'}),
            'genre': forms.Select(attrs={'class': 'form-select'}),
            'plateformes': PlateformeCheckboxWidget(),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }


class ProgressionForm(forms.ModelForm):
    class Meta:
        model = Progression
        fields = ['saison_actuelle', 'episode_actuel', 'terminee']
        widgets = {
            'saison_actuelle': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'episode_actuel': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'terminee': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class EvaluationForm(forms.ModelForm):
    NOTE_CHOICES = [(i, f'{i} ⭐') for i in range(1, 11)]
    
    note = forms.ChoiceField(
        choices=NOTE_CHOICES,
        widget=forms.RadioSelect(attrs={'class': 'star-rating-input'}),
        label='Note'
    )

    class Meta:
        model = Evaluation
        fields = ['note', 'commentaire']
        widgets = {
            'commentaire': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }


class RechercheForm(forms.Form):
    q = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Rechercher une série...'})
    )
    note_min = forms.DecimalField(
        required=False,
        min_value=0,
        max_value=10,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Note min'})
    )
    genre = forms.ModelChoiceField(
        queryset=None,
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'}),
        empty_label="Tous les genres"
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from .models import Genre
        self.fields['genre'].queryset = Genre.objects.all()

