
from django import forms
from .models import Book


class BookForm(forms.ModelForm):

    class Meta:
        model = Book
        fields = [
            'titre',
            'auteur',
            'description',
            'fichier_pdf',
            'couverture',
            'categorie',
        ]

        widgets = {
            'description': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Description du livre...'
            }),
        }
