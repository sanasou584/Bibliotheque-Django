from django import forms
from .models import Livre, Emprunt


class LivreForm(forms.ModelForm):
    class Meta:
        model = Livre

        fields = [
            'titre',
            'auteur',
            'date_publication',
            'disponible'
        ]

        widgets = {
            'date_publication': forms.DateInput(
                format='%Y-%m-%d',
                attrs={'type': 'date'}
            )
        }


class LivreModificationForm(LivreForm):
    class Meta(LivreForm.Meta):
        fields = [
            'titre',
            'auteur',
            'date_publication'
        ]


class EmpruntForm(forms.ModelForm):
    class Meta:
        model = Emprunt
        fields = ['nom_emprunteur']