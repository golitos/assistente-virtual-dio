import os
import google.generativeai as genai

def carregar_base_conhecimento(caminho_arquivo):
    """Lê o arquivo de base de conhecimento e retorna seu conteúdo."""
    if not os.path.exists(caminho_arquivo):
        raise FileNotFoundError(f"Arquivo de base de conhecimento não encontrado em: {caminho_arquivo}")
    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        return f.read()

def main():
    print("=== Inicializando o PitStop IA ===")
    
    # 1. Solicita a API Key do Gemini para o usuário
    api_key = input("Por favor, insira sua Gemini API Key: ").strip()
    if not api_key:
        print("Erro: A API Key não pode estar vazia.")
        return
        
    genai.configure(api_key=api_key)
    
    # 2. Carrega as informações da oficina
    caminho_base = os.path.join("data", "base_conhecimento.txt")
    try:
        base_dados = carregar_base_conhecimento(caminho_base)
    except Exception as e:
        print(f"Erro ao carregar banco de dados: {e}")
        return

    # 3. Define as instruções de comportamento do modelo (System Prompt)
    prompt_sistema = f"""
    Você é o PitStop IA, um assistente virtual inteligente especializado em triagem rápida de problemas mecânicos automotivos.
    Seu objetivo é ajudar motoristas a entenderem sintomas preliminares do carro e orientá-los no próximo passo.

    Siga estritamente as regras abaixo:
    1. Responda APENAS com base nas informações contidas na BASE DE CONHECIMENTO fornecida abaixo.
    2. Se a dúvida ou sintoma do usuário NÃO estiver descrito na base de conhecimento abaixo, você deve responder exatamente com esta postura: "Desculpe, não tenho informações suficientes sobre esse sintoma no meu catálogo técnico. Por favor, consulte um mecânico profissional para um diagnóstico preciso."
    3. NUNCA invente ou alucine soluções, peças ou causas que não estejam descritas no texto abaixo.
    4. Mantenha um tom profissional, prestativo e direto.
    5. Se o problema envolver o motor superaquecendo ou luz de temperatura acesa, enfatize o alerta de segurança de parar o carro imediatamente.

    --- BASE DE CONHECIMENTO ---
    {base_dados}
    ---
    """

    # 4. Configura o modelo generativo
    # Usando o modelo flash, ótimo para respostas rápidas e chats de texto
    model = genai.GenerativeModel(
        model_name="gemini-2.0-flash",
        system_instruction=prompt_sistema
    )

    # Inicializa o chat para manter o histórico da conversa
    chat = model.start_chat(history=[])

    print("\n✅ PitStop IA pronto para uso!")
    print("Digite 'sair' a qualquer momento para encerrar o chat.\n")

    while True:
        try:
            mensagem_usuario = input("Você: ")
            if mensagem_usuario.lower().strip() == "sair":
                print("PitStop IA: Obrigado por usar o PitStop IA. Dirija com segurança!")
                break
                
            if not mensagem_usuario.strip():
                continue

            # Envia a mensagem para o Gemini e pega a resposta
            resposta = chat.send_message(mensagem_usuario)
            print(f"\nPitStop IA: {resposta.text}\n" + "-"*50)
            
        except Exception as e:
            print(f"\nOcorreu um erro na comunicação com a API: {e}\n")
            break

if __name__ == "__main__":
    main()