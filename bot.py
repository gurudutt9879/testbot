from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from groq import Groq
import os

app = FastAPI()

# CORS (for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

class Query(BaseModel):
    message: str


@app.post("/chat")
def chat(query: Query):
    user_msg = query.message

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a friendly chatbot that greets users politely."},
            {"role": "user", "content": user_msg}
        ]
    )

    reply = response.choices[0].message.content

    return {"reply": reply}