# Cheatsheet — Claude Code no VSCode

Referência rápida para uso do dia a dia.

---

## Atalhos no VSCode

| Ação | Mac | Windows |
|------|-----|---------|
| Abrir chat do Claude | `Cmd+Shift+P` → "Claude Code" | `Ctrl+Shift+P` → "Claude Code" |
| Paleta de comandos | `Cmd+Shift+P` | `Ctrl+Shift+P` |
| Terminal integrado | `Cmd+J` | `Ctrl+J` |
| Navegar entre arquivos | `Cmd+P` | `Ctrl+P` |
| Buscar no projeto | `Cmd+Shift+F` | `Ctrl+Shift+F` |

---

## Modelos Disponíveis

| Modelo | Quando usar |
|--------|-------------|
| **Claude Sonnet** | Uso geral, rápido e equilibrado ✅ |
| **Claude Opus** | Tarefas complexas, raciocínio profundo |
| **Claude Haiku** | Tarefas simples, mais barato |

---

## Técnicas de Prompt

### Seja específico
```
❌ "Me ajuda com este email"
✅ "Reescreva este email para ser mais direto e profissional, mantendo no máximo 3 parágrafos"
```

### Dê contexto
```
❌ "Analisa esse arquivo"
✅ "Analisa o arquivo log.txt e me diz quais erros ocorreram entre 10h e 11h de hoje"
```

### Peça formato específico
```
❌ "Resume isso"
✅ "Resume em 3 bullet points, cada um com no máximo 1 linha"
```

### Use @arquivo para dar contexto
```
@contexto-cliente.md Baseado nos dados deste cliente, qual seria a melhor abordagem de upsell?
```

---

## Comandos Úteis no Chat

| Comando | O que faz |
|---------|-----------|
| `/clear` | Limpa o histórico da conversa |
| `/help` | Mostra ajuda e comandos disponíveis |
| `@arquivo` | Referencia um arquivo do projeto |

---

## Estrutura do CLAUDE.md

```markdown
# Nome do Projeto

Breve descrição do projeto.

## Contexto
- O que é o projeto
- Quem usa
- Tecnologias principais

## Instruções para o Claude
- Como o Claude deve se comportar
- O que deve e não deve fazer
- Convenções do time
```

---

## Custo Estimado (API)

| Modelo | Input | Output |
|--------|-------|--------|
| Sonnet | $3/M tokens | $15/M tokens |
| Haiku | $0.25/M tokens | $1.25/M tokens |

> Uma conversa típica de 30 minutos custa menos de $0.10.
