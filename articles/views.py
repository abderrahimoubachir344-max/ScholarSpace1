
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .models import Article
from .forms import ArticleForm


@login_required
def upload_article(request):

    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)

        if form.is_valid():
            article = form.save(commit=False)
            article.uploaded_by = request.user
            article.status = 'pending'
            article.save()

            return redirect('profile')

    else:
        form = ArticleForm()

    return render(request, 'articles/upload_article.html', {
        'form': form
    })
