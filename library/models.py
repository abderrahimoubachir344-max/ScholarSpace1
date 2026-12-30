from django.db import models
from django.contrib.auth.models import User


class Book(models.Model):

    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('approved', 'Approuvé'),
        ('rejected', 'Refusé'),
    ]

    titre = models.CharField(max_length=200)
    auteur = models.CharField(max_length=150)
    description = models.TextField()

    fichier_pdf = models.FileField(upload_to='books/pdfs/')
    couverture = models.ImageField(
        upload_to='books/covers/',
        blank=True,
        null=True
    )

    categorie = models.CharField(max_length=100)

    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='books'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    date_ajout = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre