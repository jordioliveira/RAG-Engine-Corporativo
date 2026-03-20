import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

print("="*50)
print("🩺 DIAGNÓSTICO DE MODELOS DE TEXTO")
print("="*50)

try:
    encontrou = False
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"✅ Use este modelo no chat: {m.name}")
            encontrou = True
            
    if not encontrou:
        print("❌ Nenhum modelo de texto encontrado.")
except Exception as e:
    print(f"Erro: {e}")