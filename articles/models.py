from django.db import models
from django.contrib.auth.models import User


class Article(models.Model):

    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('approved', 'Approuvé'),
        ('rejected', 'Refusé'),
    ]

    titre = models.CharField(max_length=250)
    auteurs = models.CharField(max_length=250)
    resume = models.TextField()

    fichier_pdf = models.FileField(
        upload_to='articles/pdfs/'
    )

    domaine = models.CharField(max_length=100)

    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='articles'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    date_publication = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre