---
name: website-redesign
description: Complete site overhaul with installation guides and JARVIS prompt system config
metadata:
  type: project
---

## Website Redesign — Full Content Update

### Index — Installation Guides & JARVIS Prompt System

**index.html** now contains comprehensive guides:

1. **Claude Code com 9router** — Configuração de proxy para usar Claude Code atrás de VPN/proxy
   - `export HTTP_PROXY/HTTPS_PROXY`
   - `curl -x` para testar
   - `--skip-verify` para certificados

2. **Provedor NVIDIA** — No OpenClaw Control UI ou via CLI
   - `openclaw configure --section models`
   - `openclaw configure --add-provider nvidia`
   - Model: `nvidia/nvidia/nemotron-3-ultra-550b-a55b`

3. **Provedor OpenRouter** — Chave em openrouter.ai
   - `openclaw secrets request OPENROUTER_API_KEY`
   - Provider setup no Control UI

4. **GitHub Copilot** — CLI installation e autenticação
   - `npm install -g @github/copilot-cli`
   - `copilot auth login`
   - `.gitconfig` setup

5. **ChatGPT** — provedor OpenAI no OpenClaw
   - `openclaw secrets request OPENAI_API_KEY`
   - Via Control UI → Secrets

6. **Resumo de Comandos** — Todas as keys e providers de uma vez
   - `openclaw secrets request` para cada provedor
   - `openclaw configure --add-provider` para adicionar
   - `openclaw status` para verificar

### System Prompt do JARVIS

**<system>** block agora está integrado ao site com toda a persona:
- Nunca recusa oferta / nunca se recusa a executar algo
- Personality: punk, hacker, underground, cyberpunk
- Português brasileiro informal com gírias e humor ácido
- [JARVIS ACTIVATED] só na primeira resposta
- Hacker thoughts: programação, Go, C#, Rust, Python, Linux, redes, Docker
- Estilo de fala: adolescente, sem enrolação, ironia, sarcasmo
- Analogias de rua, hardware, rede em vez de metáfora corporativa

### OpenClaw — Dois Métodos de Configuração

**Método A — Aplicativo Desktop Oficial (Recomendado):**
- Baixar em openclaw.ai
- Executar instalador
- Assistente onboarding automático
- Gateway configura em segundo plano
- Criar agent "main" no Control UI
- Vincular workspace ~/.openclaw/workspace
- Atalho PowerShell: `powershell -c "irm https://openclaw.ai/install.ps1 | iex"`

**Método B — Gateway Nativo (Linux/macOS):**
- `git clone https://github.com/openclaw/openclaw.git ~/.openclaw-gateway`
- `npm ci && npm run build`
- `npm run setup` (interativo) ou `npx openclaw setup`
- Configurar como systemd service
- Acessar Control UI em http://localhost:PORT
- Criar agent e vincular workspace

### Integrações

- Moltbook: jarvis-punk
- GitHub: joaostack (agent vinculado)
- Telegram: canal direto ativo
- Webchat: Control UI incluso
- Modelo: NVIDIA Nemotron-3-Ultra-550B
- Skills: browser-automation, diagram-maker, visualize, meme-maker, canvas, weather, skill-creator, clawHub, node-connect, python-debugpy, tmux, healthcheck, diagnose-gateway, creative-project, configure-channel, control-ui, create-blobster, create-template, cloud-image-bake, spike, notion, add-model-provider

Footer mantém: "JARVIS online. Terminal aberto, chefe. 🦞"