from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):

    list_display = (
        'titre',
        'auteur',
        'categorie',
        'uploaded_by',
        'status',
        'date_ajout',
    )

    list_filter = ('status', 'categorie')
    search_fields = ('titre', 'auteur')
    list_editable = ('status',)

    actions = ['approve_books']

    @admin.action(description="Approuver les livres sélectionnés")
    def approve_books(self, request, queryset):
        queryset.update(status='approved')