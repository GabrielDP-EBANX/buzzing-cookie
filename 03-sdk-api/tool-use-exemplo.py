"""
Tool Use: o Claude decide quando chamar uma função externa.

Neste exemplo, o Claude pode consultar o status de um pagamento
chamando uma função local. Você pergunta em linguagem natural e
ele sabe quando precisa buscar os dados reais.

Roda com: python3 tool-use-exemplo.py
"""

import anthropic
import json

client = anthropic.Anthropic()

# Simula um banco de dados de pagamentos
PAGAMENTOS = {
    "pay_001": {"status": "aprovado", "valor": 250.00, "cliente": "João Silva"},
    "pay_002": {"status": "pendente", "valor": 1500.00, "cliente": "Maria Souza"},
    "pay_003": {"status": "recusado", "valor": 300.00, "cliente": "Pedro Lima"},
}

def consultar_pagamento(payment_id: str) -> dict:
    """Busca os dados de um pagamento pelo ID."""
    if payment_id in PAGAMENTOS:
        return PAGAMENTOS[payment_id]
    return {"erro": f"Pagamento {payment_id} não encontrado"}

# Define a ferramenta que o Claude pode usar
FERRAMENTA_PAGAMENTO = {
    "name": "consultar_pagamento",
    "description": "Consulta o status e detalhes de um pagamento pelo ID",
    "input_schema": {
        "type": "object",
        "properties": {
            "payment_id": {
                "type": "string",
                "description": "O ID do pagamento (ex: pay_001)"
            }
        },
        "required": ["payment_id"]
    }
}

def perguntar(pergunta: str):
    """Envia uma pergunta ao Claude e processa chamadas de ferramenta."""
    print(f"\nPergunta: {pergunta}")
    print("-" * 40)

    mensagens = [{"role": "user", "content": pergunta}]

    # Primeira chamada: Claude analisa e decide se precisa usar a ferramenta
    resposta = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        tools=[FERRAMENTA_PAGAMENTO],
        messages=mensagens
    )

    # Se o Claude quer usar a ferramenta, executamos e devolvemos o resultado
    if resposta.stop_reason == "tool_use":
        chamada = next(b for b in resposta.content if b.type == "tool_use")
        resultado = consultar_pagamento(chamada.input["payment_id"])

        # Adicionamos o resultado da ferramenta e pedimos a resposta final
        mensagens.append({"role": "assistant", "content": resposta.content})
        mensagens.append({
            "role": "user",
            "content": [{
                "type": "tool_result",
                "tool_use_id": chamada.id,
                "content": json.dumps(resultado, ensure_ascii=False)
            }]
        })

        resposta = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            tools=[FERRAMENTA_PAGAMENTO],
            messages=mensagens
        )

    print(resposta.content[0].text)


if __name__ == "__main__":
    perguntar("Qual o status do pagamento pay_002?")
    perguntar("O pagamento pay_003 foi aprovado ou não?")
    perguntar("Me fala sobre o pagamento pay_999")
