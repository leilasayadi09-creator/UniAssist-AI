import os
from dotenv import load_dotenv
from google import genai

# Charger la cle API
load_dotenv()

cle_api = os.getenv("GEMINI_API_KEY")

# Connexion a Gemini
client = genai.Client(api_key=cle_api)

# Envoyer une question a Gemini
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explique le RAG en trois phrases simples."
)

# Afficher la reponse
print("\nReponse de Gemini :\n")
print(response.text)