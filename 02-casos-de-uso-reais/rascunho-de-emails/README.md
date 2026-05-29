# Rascunho de E-mails para Clientes

Use o Claude para escrever e-mails técnicos profissionais para clientes, sem perder tempo com rascunhos.

## Como usar no VSCode

1. Abra o arquivo `contexto-cliente.md` para ver os dados do cliente
2. Abra o chat do Claude Code
3. Use um dos prompts abaixo

---

## Prompt: E-mail de Incidente

```
Com base no arquivo contexto-cliente.md, escreva um e-mail profissional em português
comunicando que houve uma instabilidade na nossa API entre 10:45 e 11:00 do dia 15/01/2024,
que afetou o processamento de pagamentos do cliente.

O e-mail deve:
- Ser direto e transparente, sem esconder o problema
- Explicar o impacto de forma simples (sem jargões técnicos)
- Informar que o problema foi resolvido
- Indicar que estamos monitorando para garantir que não volte
- Oferecer uma call se o cliente quiser mais detalhes
- Ter um tom profissional mas empático
```

---

## Prompt: E-mail de Follow-up Pós-integração

```
Com base no arquivo contexto-cliente.md, escreva um e-mail de follow-up
para verificar como está indo a integração do cliente com nossa API.

O e-mail deve:
- Ser breve (máximo 5 parágrafos)
- Perguntar se está tudo funcionando bem
- Oferecer ajuda proativa para otimizações
- Mencionar que temos documentação e suporte disponíveis
- Sugerir uma reunião de revisão em 2 semanas
```

---

## Prompt: E-mail de Apresentação de Nova Feature

```
Com base no arquivo contexto-cliente.md, escreva um e-mail apresentando
nossa nova funcionalidade de Pix automático para o cliente.

O e-mail deve:
- Explicar o que é a feature e qual problema ela resolve para o cliente
- Destacar os principais benefícios (velocidade, custo, experiência do usuário)
- Incluir um call-to-action claro (agendar demo ou acessar documentação)
- Ser entusiasmante mas sem exageros
```
