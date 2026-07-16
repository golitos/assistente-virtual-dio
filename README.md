# 🛠️ Assistente de Diagnóstico Rápido: PitStop IA

> **Curso:** BootCamp Bradesco - GenAI, Dados & Cyber

---

## 📢 1. O Pitch (Problema & Solução)

### O Problema
Muitos motoristas enfrentam dificuldades ao perceber barulhos, luzes no painel ou comportamentos estranhos em seus veículos. A falta de informação acessível gera ansiedade, medo de ser enganado em oficinas e, pior, pode fazer com que o usuário ignore problemas graves que afetam sua segurança. Por outro lado, oficinas mecânicas gastam muito tempo respondendo a dúvidas repetitivas de triagem inicial.

### A Solução
O **PitStop IA** é um assistente virtual inteligente que atua na triagem e suporte prévio de problemas automotivos. Utilizando uma base de conhecimento confiável com procedimentos e sintomas comuns, o assistente ajuda o usuário a:
1. Entender os sintomas do carro (ex: barulho ao frear, motor aquecendo).
2. Avaliar a gravidade da situação.
3. Tomar a melhor decisão (ex: encostar o carro imediatamente ou agendar uma manutenção preventiva).

---

## 📝 2. Documentação e Comportamento

### Para quem serve?
Para proprietários de veículos que buscam entender sintomas preliminares de falhas mecânicas e precisam de uma orientação rápida e segura sobre o que fazer a seguir.

### Diretrizes de Comportamento do Assistente
Para garantir a segurança e confiabilidade das respostas, o assistente segue regras rígidas de comportamento (*System Instructions*):
* **Fidelidade à Base de Conhecimento:** Ele responde **apenas** com base nas informações contidas no arquivo `base_conhecimento.txt`.
* **Zero Alucinação:** Se o usuário perguntar sobre um defeito ou peça que não esteja na base de dados, o assistente deve responder honesta e educadamente que não possui essa informação em seu catálogo e sugerir que ele consulte um mecânico profissional.
* **Foco em Segurança:** Problemas graves (como superaquecimento ou falha de freios) devem ser sinalizados com alertas de segurança claros, orientando o motorista a parar o carro imediatamente.
* **Próximo Passo:** Sempre terminar a resposta sugerindo uma ação prática (ex: "Recomendamos agendar uma verificação do sistema de freios").

---

## 📂 3. Estrutura do Repositório

```text
assistente-suporte-mecanico/
│
├── dados/
│   └── base_conhecimento.txt       # Base de dados em formato de texto
│
├── src/
│   └── assistente.py               # Código-fonte principal do chatbot
│
├── avaliacao/
│   └── testes_metricas.md          # Relatório simplificado de testes do assistente
│
├── README.md                       # Documentação principal (este arquivo)
└── requirements.txt                # Dependências do projeto