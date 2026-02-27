from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Agente IA Lucas")

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"status": "Agente IA Lucas online 🚀"}

@app.post("/chat")
def chat(req: ChatRequest):
    return {"reply": f"Recebi sua mensagem: {req.message}"}
