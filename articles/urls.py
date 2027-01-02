
from django.urls import path
from . import views

urlpatterns = [
    path('upload/', views.upload_article, name='upload_article'),
    path('<int:article_id>/', views.article_detail, name='article_detail'),
]
