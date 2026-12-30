from django.contrib import admin
from .models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):

    list_display = (
        'titre',
        'auteurs',
        'domaine',
        'uploaded_by',
        'status',
        'date_publication',
    )

    list_filter = ('status', 'domaine')
    search_fields = ('titre', 'auteurs')
    list_editable = ('status',)

    actions = ['approve_articles']

    @admin.action(description="Approuver les articles sélectionnés")
    def approve_articles(self, request, queryset):
        queryset.update(status='approved')