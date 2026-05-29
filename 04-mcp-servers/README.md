# 04 — MCP Servers

MCP (Model Context Protocol) é o jeito de conectar o Claude a ferramentas externas — como Slack, Notion, bancos de dados, APIs internas, etc.

**Analogia**: pense em MCP como "plugins" para o Claude. Sem MCP, o Claude só sabe o que você digita. Com MCP, ele consegue ler seu Slack, buscar arquivos no Google Drive, criar tickets no Jira, e muito mais.

---

## Como o MCP funciona

```
Você ──→ Claude Code ──→ MCP Server ──→ Ferramenta Externa
                                         (Slack, Notion, API...)
```

1. Você faz uma pergunta em linguagem natural
2. O Claude entende o que precisa fazer
3. Ele chama o MCP Server correto
4. O MCP Server se comunica com a ferramenta externa
5. O Claude recebe o resultado e te responde

---

## MCP Servers já disponíveis no Claude Code

O Claude Code já vem com integrações MCP prontas para usar. No VSCode:

1. Pressione `Cmd+Shift+P` → **"Claude Code: Open Settings"**
2. Na aba **Integrations**, você verá os serviços disponíveis
3. Clique em **Connect** no serviço que quiser integrar

**Exemplos de integrações disponíveis:**
- Slack — ler canais, enviar mensagens, buscar conversas
- Google Drive — ler e criar arquivos
- Gmail — ler e rascunhar emails
- Notion — criar e editar páginas
- Google Calendar — ver e criar eventos

---

## Exemplo de uso com Slack

Depois de conectar o Slack, você pode perguntar:

```
Quais foram as mensagens importantes no canal #sales hoje?
```

```
Resume o que foi discutido no canal #suporte esta semana sobre
o cliente Loja Exemplo.
```

```
Manda uma mensagem no canal #vendas avisando que o demo
com o cliente XYZ foi confirmado para amanhã às 14h.
```

---

## Exemplo Customizado

A pasta [mcp-slack-exemplo/](./mcp-slack-exemplo/) contém um exemplo de como criar seu próprio MCP Server simples para uma API interna.

Isso é mais avançado e requer programação, mas serve para mostrar o potencial de integrar o Claude com sistemas internos da empresa.

---

## Leitura Recomendada

- [Documentação oficial do MCP](https://modelcontextprotocol.io/)
- [MCP Servers disponíveis na comunidade](https://github.com/modelcontextprotocol/servers)
