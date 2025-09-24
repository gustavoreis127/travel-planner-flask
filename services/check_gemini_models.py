import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("GEMINI_API_KEY não encontrada nas variáveis de ambiente")
else:
    genai.configure(api_key=api_key)
    print("Modelos disponíveis para generateContent:")
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(m.name)
