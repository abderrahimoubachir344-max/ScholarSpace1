
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Book
from .forms import BookForm
from articles.models import Article


def home(request):
    query = request.GET.get('q', '').strip()
    document_type = request.GET.get('type', 'all')
    category = request.GET.get('category', '').strip()

    books = Book.objects.filter(status='approved')
    articles = Article.objects.filter(status='approved')

    # Recherche dans les livres
    if query:
        books = books.filter(
            Q(titre__icontains=query) |
            Q(auteur__icontains=query) |
            Q(description__icontains=query) |
            Q(categorie__icontains=query)
        )

        # Recherche dans les articles
        articles = articles.filter(
            Q(titre__icontains=query) |
            Q(auteurs__icontains=query) |
            Q(resume__icontains=query) |
            Q(domaine__icontains=query)
        )

    # Filtre par catégorie ou domaine
    if category:
        books = books.filter(categorie__icontains=category)
        articles = articles.filter(domaine__icontains=category)

    # Filtre par type de document
    if document_type == 'books':
        articles = Article.objects.none()

    elif document_type == 'articles':
        books = Book.objects.none()

    books = books.order_by('-date_ajout')
    articles = articles.order_by('-date_publication')

    context = {
        'books': books,
        'articles': articles,
        'query': query,
        'selected_type': document_type,
        'selected_category': category,
    }

    return render(request, 'home.html', context)


@login_required
def upload_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)

        if form.is_valid():
            book = form.save(commit=False)
            book.uploaded_by = request.user
            book.status = 'pending'
            book.save()

            return redirect('profile')
    else:
        form = BookForm()

    return render(request, 'library/upload_book.html', {
        'form': form
    })
