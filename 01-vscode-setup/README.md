# 01 — Setup do Claude Code no VSCode

Este guia mostra como configurar e começar a usar o Claude Code no VSCode, sem precisar mexer no terminal.

---

## 1. Instalação

### Passo 1 — Instale o VSCode

Se ainda não tiver: [code.visualstudio.com](https://code.visualstudio.com/)

### Passo 2 — Instale a extensão Claude Code

1. Abra o VSCode
2. Pressione `Cmd+Shift+X` (Mac) ou `Ctrl+Shift+X` (Windows) para abrir o painel de extensões
3. Pesquise por **"Claude Code"**
4. Clique em **Install**

Ou acesse diretamente: [Extensão Claude Code no Marketplace](https://marketplace.visualstudio.com/items?itemName=anthropic.claude-code)

### Passo 3 — Faça login

Após instalar, um painel do Claude Code vai aparecer na barra lateral esquerda.

1. Clique no ícone do Claude Code
2. Clique em **Sign in**
3. Faça login com sua conta Anthropic (ou crie uma em [console.anthropic.com](https://console.anthropic.com/))

---

## 2. Primeiros Passos

### Abrir o Chat

- Pressione `Cmd+Shift+P` (Mac) ou `Ctrl+Shift+P` (Windows)
- Digite **"Claude"** e selecione **"Claude Code: Open Chat"**
- Ou clique no ícone do Claude na barra lateral

### Dar contexto de um arquivo

Para que o Claude veja o conteúdo de um arquivo específico:

1. Abra o arquivo no editor
2. No chat, digite `@` e selecione o arquivo
3. Ou simplesmente descreva o que você quer — o Claude consegue ler os arquivos abertos automaticamente

### Abrir este repositório no VSCode

```
File > Open Folder > selecione a pasta buzzing-cookie
```

Com a pasta aberta, o Claude já vai ler o `CLAUDE.md` e entender o contexto do projeto.

---

## 3. Atalhos Úteis

| Ação | Mac | Windows |
|------|-----|---------|
| Abrir extensões | `Cmd+Shift+X` | `Ctrl+Shift+X` |
| Paleta de comandos | `Cmd+Shift+P` | `Ctrl+Shift+P` |
| Terminal integrado | `Cmd+J` | `Ctrl+J` |
| Navegar entre arquivos | `Cmd+P` | `Ctrl+P` |

---

## 4. Configurando um Projeto (CLAUDE.md)

O arquivo `CLAUDE.md` na raiz do projeto é lido automaticamente pelo Claude Code toda vez que você abre o projeto. É nele que você explica o contexto do seu trabalho.

Veja o exemplo deste repositório: [CLAUDE.md](../CLAUDE.md)

**Exemplos do que colocar no CLAUDE.md:**
- O que o projeto faz
- Quais ferramentas/APIs ele usa
- Convenções do time
- O que o Claude deve ou não fazer

---

## 5. Próximos Passos

Agora que está configurado, explore os casos de uso:

👉 [02 — Casos de Uso Reais para SEs](../02-casos-de-uso-reais/README.md)

---

## Prompts Prontos

Veja uma lista de prompts testados para usar no dia a dia:

👉 [exemplos-de-prompts.md](./exemplos-de-prompts.md)
