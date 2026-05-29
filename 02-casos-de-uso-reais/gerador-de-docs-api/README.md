# Gerador de Documentação de API

Transforme um arquivo OpenAPI (swagger) em documentação legível para clientes.

## Como usar no VSCode

1. Abra o arquivo `exemplo-openapi.yaml` no VSCode
2. Abra o chat do Claude Code (`Cmd+Shift+P` → "Claude Code: Open Chat")
3. Cole o prompt abaixo no chat

## Prompt

```
Leia o arquivo exemplo-openapi.yaml que está aberto e gere uma documentação em Markdown
para desenvolvedores que vão integrar com esta API pela primeira vez.

A documentação deve ter:
- Uma descrição simples do que a API faz
- Tabela com todos os endpoints (método, rota, descrição)
- Para cada endpoint: o que ele faz, quais parâmetros aceita e exemplo de resposta
- Seção de autenticação
- Seção de erros comuns

Use linguagem clara, sem jargões desnecessários.
```

## Arquivo de Exemplo
