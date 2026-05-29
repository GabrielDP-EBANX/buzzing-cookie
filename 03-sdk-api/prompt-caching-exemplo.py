"""
Prompt Caching: economize tokens ao trabalhar com contextos grandes.

Quando você tem um documento longo (manual, contrato, documentação de API)
e quer fazer várias perguntas sobre ele, o caching evita reprocessar
o mesmo texto a cada pergunta — reduzindo custo e latência.

Roda com: python3 prompt-caching-exemplo.py
"""

import anthropic

client = anthropic.Anthropic()

# Documento longo que vai ser reutilizado em várias perguntas
# Em produção, isso seria um contrato, manual ou documentação real
DOCUMENTO_LONGO = """
CONTRATO DE PRESTAÇÃO DE SERVIÇOS DE PAGAMENTO

Cláusula 1 — Das Partes
A EBANX S.A., inscrita no CNPJ 21.018.182/0001-55, com sede em Curitiba/PR,
doravante denominada CONTRATADA, e a empresa LOJA EXEMPLO S.A., denominada CONTRATANTE.

Cláusula 2 — Do Objeto
A CONTRATADA se compromete a fornecer serviços de processamento de pagamentos,
incluindo cartão de crédito, boleto bancário e Pix, para as transações realizadas
no e-commerce da CONTRATANTE.

Cláusula 3 — Das Taxas
3.1 - Cartão de crédito: 3,5% por transação aprovada
3.2 - Boleto bancário: R$ 2,50 por boleto gerado
3.3 - Pix: 0,9% por transação, mínimo de R$ 0,30
3.4 - Chargeback: R$ 50,00 por contestação, independente do resultado

Cláusula 4 — Do Prazo de Repasse
4.1 - Cartão de crédito: D+30 (trinta dias úteis após a transação)
4.2 - Boleto: D+2 (dois dias úteis após a confirmação do pagamento)
4.3 - Pix: D+1 (um dia útil após a transação)

Cláusula 5 — Do Limite de Transações
5.1 - Volume máximo mensal: R$ 5.000.000,00 (cinco milhões de reais)
5.2 - Valor máximo por transação: R$ 50.000,00 (cinquenta mil reais)
5.3 - Transações acima do limite requerem aprovação prévia da CONTRATADA

Cláusula 6 — Da Vigência
O presente contrato tem vigência de 24 (vinte e quatro) meses a partir da data
de assinatura, renovando-se automaticamente por iguais períodos.

Cláusula 7 — Da Rescisão
7.1 - Rescisão sem justa causa: aviso prévio de 60 dias
7.2 - Rescisão por justa causa: imediata, sem ônus para a parte prejudicada
7.3 - Multa rescisória: 3 meses de faturamento médio dos últimos 6 meses

Cláusula 8 — Do Suporte
8.1 - Suporte técnico: disponível 24/7 via sistema de tickets
8.2 - SLA de resposta: crítico (2h), alto (8h), médio (24h), baixo (72h)
8.3 - Gerente de conta dedicado disponível em horário comercial

Cláusula 9 — Da Segurança e Compliance
9.1 - A CONTRATADA é certificada PCI-DSS nível 1
9.2 - Todos os dados são criptografados em trânsito e em repouso
9.3 - A CONTRATANTE não deve armazenar dados de cartão em seus sistemas
""" * 3  # Multiplicado para simular documento mais longo

def perguntar_com_cache(pergunta: str):
    """Faz perguntas sobre o documento usando cache para o contexto."""
    print(f"\nPergunta: {pergunta}")

    resposta = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system=[
            {
                "type": "text",
                "text": "Você é um assistente especialista em contratos. Responda de forma clara e concisa.",
            },
            {
                "type": "text",
                "text": DOCUMENTO_LONGO,
                "cache_control": {"type": "ephemeral"},  # Cache aqui!
            }
        ],
        messages=[{"role": "user", "content": pergunta}]
    )

    uso = resposta.usage
    print(f"Resposta: {resposta.content[0].text}")
    print(f"[Tokens — entrada: {uso.input_tokens}, cache criado: {getattr(uso, 'cache_creation_input_tokens', 0)}, cache lido: {getattr(uso, 'cache_read_input_tokens', 0)}]")


if __name__ == "__main__":
    print("=== Primeira pergunta (cria o cache) ===")
    perguntar_com_cache("Qual é a taxa para transações via Pix?")

    print("\n=== Segunda pergunta (lê do cache — mais rápido e barato) ===")
    perguntar_com_cache("Em quanto tempo o dinheiro de boleto cai na conta?")

    print("\n=== Terceira pergunta (continua usando o cache) ===")
    perguntar_com_cache("Qual é a multa rescisória se eu quiser cancelar o contrato?")
