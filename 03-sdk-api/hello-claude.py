"""
Exemplo mais simples possível de chamada à API do Claude.
Roda com: python3 hello-claude.py
"""

import anthropic

# Inicializa o cliente (usa a variável de ambiente ANTHROPIC_API_KEY)
client = anthropic.Anthropic()

# Envia uma mensagem e recebe a resposta
resposta = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": "Olá! Me explique em 2 frases o que você pode fazer para ajudar um Solutions Engineer."
        }
    ]
)

# Imprime o texto da resposta
print(resposta.content[0].text)
