# 03 — SDK e API do Claude

Exemplos de como chamar o Claude via código Python. Útil para quem quer automatizar tarefas ou integrar o Claude em scripts internos.

## Pré-requisitos

1. Python 3.8 ou superior instalado
2. Uma API Key da Anthropic ([console.anthropic.com](https://console.anthropic.com/))

## Configuração

```bash
# Instalar o SDK da Anthropic
pip3 install anthropic

# Configurar sua API Key (substitua pelo valor real)
export ANTHROPIC_API_KEY="sk-ant-..."
```

> **Dica**: No VSCode, abra o terminal integrado com `Cmd+J` (Mac) ou `Ctrl+J` (Windows).

## Exemplos

| Arquivo | O que faz |
|---------|-----------|
| [hello-claude.py](./hello-claude.py) | Primeira chamada à API — o mais simples possível |
| [tool-use-exemplo.py](./tool-use-exemplo.py) | Claude decide quando chamar uma função externa |
| [prompt-caching-exemplo.py](./prompt-caching-exemplo.py) | Cache para contextos grandes (economiza tokens) |

## Como rodar

```bash
# No terminal integrado do VSCode:
python3 hello-claude.py
python3 tool-use-exemplo.py
python3 prompt-caching-exemplo.py
```
