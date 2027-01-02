
from django.urls import path
from . import views

urlpatterns = [
    path("chatbot/", views.chatbot, name="chatbot"),
    path(
        "recherche/",
        views.intelligent_search,
        name="intelligent_search"
    ),
    path(
    "resume/<str:document_type>/<int:document_id>/",
    views.generate_summary,
    name="generate_summary"
),
]
