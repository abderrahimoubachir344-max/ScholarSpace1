
from django import forms
from .models import Article


class ArticleForm(forms.ModelForm):

    class Meta:
        model = Article
        fields = [
            'titre',
            'auteurs',
            'resume',
            'fichier_pdf',
            'domaine',
        ]

        widgets = {
            'resume': forms.Textarea(attrs={
                'rows': 5,
                'placeholder': 'Résumé de l’article scientifique...'
            }),
        }
