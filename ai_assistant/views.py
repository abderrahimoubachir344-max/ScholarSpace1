
from library.models import Book
from articles.models import Article

from django.shortcuts import render, get_object_or_404
from django.utils.html import strip_tags
from django.contrib.auth.decorators import login_required

from library.models import Book
from articles.models import Article
from .utils import extract_pdf_text

import requests

import requests

from django.shortcuts import render


def chatbot(request):
    reponse = ""
    question = ""

    if request.method == "POST":
        question = request.POST.get("question", "").strip()

        if question:
            try:
                url = "http://localhost:11434/api/generate"

                data = {
                    "model": "llama3.2:3b",
                    "prompt": (
                        "Tu es ScholarBot, un assistant intelligent "
                        "spécialisé dans les livres, les études et "
                        "la recherche scientifique. "
                        "Réponds clairement en français.\n\n"
                        f"Question : {question}"
                    ),
                    "stream": False
                }

                response = requests.post(
                    url,
                    json=data,
                    timeout=120
                )

                response.raise_for_status()
                reponse = response.json().get(
                    "response",
                    "Aucune réponse reçue."
                )

            except requests.exceptions.RequestException:
                reponse = (
                    "Erreur : impossible de contacter le modèle IA. "
                    "Vérifiez que Ollama est démarré."
                )

    return render(request, "ai_assistant/chatbot.html", {
        "question": question,
        "reponse": reponse
    })

def intelligent_search(request):
    question = ""
    reponse = ""
    documents = []

    if request.method == "POST":
        question = request.POST.get("question", "").strip()

        if question:
            books = Book.objects.filter(
                status="approved"
            ).order_by("-date_ajout")[:10]

            articles = Article.objects.filter(
                status="approved"
            ).order_by("-date_publication")[:10]

            context = []

            for book in books:
                context.append(
                    f"TYPE: Livre\n"
                    f"TITRE: {book.titre}\n"
                    f"AUTEUR: {book.auteur}\n"
                    f"CATEGORIE: {book.categorie}\n"
                    f"DESCRIPTION: {book.description[:1200]}"
                )

                documents.append({
                    "type": "Livre",
                    "titre": book.titre,
                    "url": None,
                })

            for article in articles:
                context.append(
                    f"TYPE: Article scientifique\n"
                    f"TITRE: {article.titre}\n"
                    f"AUTEURS: {article.auteurs}\n"
                    f"DOMAINE: {article.domaine}\n"
                    f"RESUME: {article.resume[:1200]}\n"
                    f"CONTENU: {article.contenu[:1500]}"
                )

                documents.append({
                    "type": "Article",
                    "titre": article.titre,
                    "url": f"/articles/{article.id}/",
                })

            if not context:
                reponse = (
                    "Aucun livre ou article approuvé "
                    "n'est disponible pour le moment."
                )
            else:
                prompt = f"""
Tu es ScholarBot, assistant de recherche de ScholarSpace.

Réponds à la question en utilisant uniquement les documents
fournis ci-dessous.

Si les documents ne contiennent pas assez d'informations,
explique-le clairement. Ne fabrique pas de références.

Question de l'utilisateur :
{question}

Documents disponibles :
{"\n\n".join(context)}

Donne une réponse claire et structurée en français.
"""

                try:
                    response = requests.post(
                        "http://localhost:11434/api/generate",
                        json={
                            "model": "llama3.2:3b",
                            "prompt": prompt,
                            "stream": False
                        },
                        timeout=180
                    )

                    response.raise_for_status()
                    reponse = response.json().get(
                        "response",
                        "Aucune réponse reçue."
                    )

                except requests.exceptions.RequestException:
                    reponse = (
                        "Impossible de contacter Ollama. "
                        "Vérifiez que le service est démarré."
                    )

    return render(
        request,
        "ai_assistant/intelligent_search.html",
        {
            "question": question,
            "reponse": reponse,
            "documents": documents,
        }
    )

@login_required
def generate_summary(request, document_type, document_id):

    summary = ""
    error = ""
    title = ""

    if document_type == "book":
        document = get_object_or_404(
            Book,
            id=document_id,
            status="approved"
        )
        title = document.titre
        file_field = document.fichier_pdf
        text = ""

        try:
            text = extract_pdf_text(file_field)

        except Exception:
            error = "Impossible de lire le fichier PDF."

    elif document_type == "article":
        document = get_object_or_404(
            Article,
            id=document_id,
            status="approved"
        )
        title = document.titre

        if document.contenu:
            text = strip_tags(document.contenu)
        elif document.fichier_pdf:
            try:
                text = extract_pdf_text(document.fichier_pdf)
            except Exception:
                error = "Impossible de lire le fichier PDF."
        else:
            text = ""

    else:
        error = "Type de document invalide."
        text = ""

    if request.method != "POST":
        error = "Veuillez utiliser le bouton de génération."

    elif not error:
        if not text.strip():
            error = "Aucun texte extractible dans ce document."

        else:
            prompt = f"""
Tu es un assistant spécialisé dans la recherche scientifique.

Rédige un résumé clair et structuré en français du document suivant.

Titre : {title}

Texte du document :
{text[:12000]}

Le résumé doit contenir :
1. Le sujet principal.
2. Les idées essentielles.
3. Les notions importantes.
4. Une conclusion courte.

Ne rajoute aucune information qui n'existe pas dans le document.
"""

            try:
                response = requests.post(
                    "http://localhost:11434/api/generate",
                    json={
                        "model": "llama3.2:3b",
                        "prompt": prompt,
                        "stream": False
                    },
                    timeout=240
                )

                response.raise_for_status()

                summary = response.json().get(
                    "response",
                    "Aucun résumé reçu."
                )

            except requests.exceptions.RequestException:
                error = (
                    "Impossible de contacter Ollama. "
                    "Vérifiez que le service est démarré."
                )

    return render(
        request,
        "ai_assistant/summary.html",
        {
            "title": title,
            "summary": summary,
            "error": error,
        }
    )
