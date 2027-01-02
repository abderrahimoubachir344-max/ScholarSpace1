
from django import forms
from .models import Article


class ArticleForm(forms.ModelForm):

    class Meta:
        model = Article

        fields = [
            'titre',
            'auteurs',
            'domaine',
            'resume',
            'contenu',
            'fichier_pdf',
        ]

        widgets = {
            'titre': forms.TextInput(attrs={
                'placeholder': 'Titre de votre article'
            }),

            'auteurs': forms.TextInput(attrs={
                'placeholder': 'Nom des auteurs'
            }),

            'domaine': forms.TextInput(attrs={
                'placeholder': 'Ex : Intelligence Artificielle'
            }),

            'resume': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Résumé de votre article...'
            }),

            'contenu': forms.Textarea(attrs={
                'rows': 15,
                'placeholder': 'Commencez à rédiger votre article ici...'
            }),
        }
