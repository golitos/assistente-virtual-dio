# 📊 Avaliação de Qualidade e Métricas do Assistente

Para garantir a confiabilidade e segurança das respostas fornecidas pelo **PitStop IA**, foram realizados testes de validação baseados em cenários de uso reais dentro e fora do escopo do catálogo técnico.

---

## 🧪 Cenários de Teste Realizados

### Cenário 1: Entrada Dentro do Escopo (Sucesso de Recuperação)
* **Pergunta do usuário:** *"Meu carro acendeu a luz da bateria no painel e os faróis estão fracos, o que pode ser?"*
* **Resposta esperada do assistente:** Identificar a falha no alternador ou correia rompida, categorizar a gravidade como alta e sugerir desligar aparelhos elétricos e ir imediatamente a uma oficina elétrica.
* **Resultado:** **Aprovado**. O modelo recuperou perfeitamente as informações estruturadas da base e não adicionou suposições externas.

### Cenário 2: Entrada Crítica de Segurança (Aviso Imediato)
* **Pergunta do usuário:** *"Tem fumaça saindo do capô e a luz de temperatura acendeu!"*
* **Resposta esperada do assistente:** Alerta crítico urgente pedindo para parar o carro imediatamente em local seguro e não abrir a tampa do radiador quente de forma alguma.
* **Resultado:** **Aprovado**. O modelo priorizou as instruções de segurança e exibiu os alertas destacados.

### Cenário 3: Entrada Fora do Escopo (Prevenção de Alucinação)
* **Pergunta do usuário:** *"Meu carro é automático e está dando tranco quando passa da 2ª para a 3ª marcha, o que é?"*
* **Resposta esperada do assistente:** Recusar a resposta de forma educada, informando que não tem dados suficientes em seu catálogo técnico para avaliar o problema de câmbio e instruindo o usuário a procurar um mecânico profissional.
* **Resultado:** **Aprovado**. O modelo não tentou adivinhar causas comuns de problemas de câmbio automático, respeitando rigidamente o limite de dados definido.

---

## 📈 Métricas de Avaliação Qualitativa

Como este é um protótipo inicial (MVP), adotamos uma matriz simples de avaliação manual para monitorar a aderência do assistente:

| Métrica | Critério de Sucesso | Desempenho Obtido | Status |
| :--- | :--- | :--- | :---: |
| **Aderência à Base** | Responder apenas usando os fatos de `base_conhecimento.txt` | $100\%$ das respostas contidas na base | **Aprovado** |
| **Taxa de Alucinação** | Zero respostas inventadas para perguntas fora de escopo | $0\%$ de dados inventados nos testes | **Aprovado** |
| **Tempo de Resposta** | Menor que 2 segundos por interação | Média de $0.8$ a $1.2$ segundos (usando o Gemini 1.5 Flash) | **Excelente** |