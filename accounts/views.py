from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm
from library.models import Book
from articles.models import Article


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {
        'form': form
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {
        'form': form
    })


@login_required
def logout_view(request):
    if request.method == 'POST':
        logout(request)

    return redirect('home')

@login_required
def profile_view(request):

    books = Book.objects.filter(
        uploaded_by=request.user
    ).order_by('-date_ajout')

    articles = Article.objects.filter(
        uploaded_by=request.user
    ).order_by('-date_publication')

    context = {
        'books': books,
        'articles': articles,
    }

    return render(request, 'accounts/profile.html', context)

@login_required
def dashboard_view(request):
    books = Book.objects.filter(
        uploaded_by=request.user
    ).order_by('-date_ajout')

    articles = Article.objects.filter(
        uploaded_by=request.user
    ).order_by('-date_publication')

    context = {
        'books': books,
        'articles': articles,
        'books_count': books.count(),
        'articles_count': articles.count(),
    }

    return render(request, 'accounts/dashboard.html', context)
