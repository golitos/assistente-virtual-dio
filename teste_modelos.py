import google.generativeai as genai

api_key = input("Cole sua API Key: ")
genai.configure(api_key=api_key)

print("\nModelos disponíveis para você:")
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(f"-> {m.name}")