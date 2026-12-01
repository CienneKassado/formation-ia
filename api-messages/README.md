# API Messages

Petite API FastAPI avec deux routes : POST /messages pour envoyer un message (JSON avec auteur et texte), GET /messages pour lister les messages reçus.

Lancer : python -m venv .venv, source .venv/bin/activate, pip install -r requirements.txt, uvicorn main:app --reload. Documentation interactive sur http://127.0.0.1:8000/docs
