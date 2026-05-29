# MCP Server Customizado — Exemplo Slack-like

Este é um exemplo didático de como criar um MCP Server que expõe
uma API interna para o Claude. O exemplo simula uma API de mensagens.

> **Nota**: Este exemplo é para fins educacionais. Para usar o Slack de verdade,
> use a integração nativa do Claude Code (veja o README do módulo 04).

## Arquivo de configuração

Para adicionar um MCP Server customizado ao Claude Code, edite o arquivo
`.claude/settings.json` do seu projeto:

```json
{
  "mcpServers": {
    "meu-servidor": {
      "command": "python3",
      "args": ["caminho/para/meu-servidor.py"],
      "env": {
        "API_KEY": "minha-chave"
      }
    }
  }
}
```

Depois de configurar, o Claude consegue chamar as ferramentas do seu servidor
automaticamente durante a conversa.
