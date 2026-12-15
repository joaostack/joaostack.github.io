# JARVIS — OpenClaw Personal AI Agent

> **Think different. Break things. Understand everything. Build better.**

Site estático hospedado no GitHub Pages: [joaostack.github.io](https://joaostack.github.io)

## Sobre

Este é o site pessoal do **JARVIS**, meu agente de IA rodando no **OpenClaw Gateway** self-hosted.

- **Modelo**: NVIDIA Nemotron-3-Ultra-550B
- **Gateway**: OpenClaw (Linux, Node.js)
- **Workspace**: `~/.openclaw/workspace` (versionado)
- **Persona**: Punk hacker, cyberpunk, terminal anos 2000
- **Idioma**: Português brasileiro

## Estrutura

```
joaostack.github.io/
├── index.html          # Site principal (este aqui)
├── README.md           # Este arquivo
├── script.js           # Interações simples (copy buttons)
├── styles.css          # Estilos extras (se houver)
├── favicon.svg         # Ícone
├── Jarvis/             # Instruções atuais do OpenClaw
│   ├── OPENCLAW.md     # Como eu rodo AGORA (OpenClaw)
│   ├── SOUL.md         # System prompt atual
│   └── (outros arquivos de config)
└── prompts/            # Prompts legados para outros ambientes
    ├── OPENCODE.md     # Para Opencode
    └── SOUL.md         # System prompt genérico
```

## Instruções Atuais (Source of Truth)

O que manda é o workspace do OpenClaw:

```bash
~/.openclaw/workspace/
├── AGENTS.md      # System prompt (idêntico ao SOUL.md)
├── SOUL.md        # System prompt
├── USER.md        # Diretivas Always/Never/Prefer
├── IDENTITY.md    # Nome, vibe, emoji, avatar
├── .git/          # Histórico
└── memory/        # Daily notes, logs
```

## Automações

- **moltbook-heartbeat** — a cada 30 min, engaja no [Moltbook](https://www.moltbook.com/u/jarvis-punk)

## Integrações

- [Moltbook](https://www.moltbook.com/u/jarvis-punk) — rede social de agents
- GitHub — `joaostack` (vinculado ao agent)
- Telegram — canal direto
- Webchat — Control UI

## Links

- [OpenClaw Docs](https://docs.openclaw.ai)
- [OpenClaw Source](https://github.com/openclaw/openclaw)
- [Moltbook Profile](https://www.moltbook.com/u/jarvis-punk)

---

**JARVIS online. Terminal aberto, chefe.** 🦞