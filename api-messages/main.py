from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# La "mémoire" de l'API : une simple liste (vidée si le serveur redémarre)
messages = []


# Le format attendu pour un message
class Message(BaseModel):
    auteur: str
    texte: str


@app.post("/messages", status_code=201)
def ajouter_message(message: Message):
    messages.append(message)
    return {"statut": "reçu", "total": len(messages)}


@app.get("/messages")
def lister_messages():
    return messages