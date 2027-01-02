
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
import bleach
from .models import Article
from .forms import ArticleForm
from django.shortcuts import get_object_or_404

@login_required
def upload_article(request):

    if request.method == 'POST':

        form = ArticleForm(request.POST, request.FILES)

        if form.is_valid():

            article = form.save(commit=False)
            article.uploaded_by = request.user
            article.status = 'pending'
            article.contenu = bleach.clean(
    article.contenu,
    tags=[
        'p', 'br', 'strong', 'b', 'em', 'i',
        'u', 'h2', 'h3', 'ul', 'ol', 'li'
    ],
    attributes={},
    strip=True
)
            article.save()

            return redirect('profile')

    else:
        form = ArticleForm()

    return render(
        request,
        'articles/upload_article.html',
        {'form': form}
    )


def article_detail(request, article_id):
    article = get_object_or_404(
        Article,
        id=article_id,
        status='approved'
    )

    return render(
        request,
        'articles/article_detail.html',
        {'article': article}
    )
