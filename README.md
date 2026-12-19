# JARVIS — guia simples do OpenClaw

Site estático em português para ajudar pessoas iniciantes a instalar o OpenClaw e configurar um assistente pessoal inspirado no JARVIS.

🌐 **Publicado em:** [joaostack.github.io](https://joaostack.github.io)

## O site

A página inicial reúne o conteúdo público do projeto em um só lugar:

- instalação para Windows, macOS e Linux;
- escolha de modelo e configuração segura de chaves;
- personalidade e arquivos de workspace;
- integrações como Webchat, Telegram, GitHub e MQTT;
- proxy/9router como opção avançada;
- dúvidas e verificações rápidas.

O visual e os textos são feitos para leitura simples, em telas grandes ou no celular. A página não usa frameworks nem dependências de build.

## Arquivos

```text
.
├── index.html       # Página única do site
├── styles.css       # Layout responsivo e identidade visual
├── script.js        # Menu móvel, abas de sistema e botões de copiar
├── favicon.svg      # Ícone do site
├── _config.yml      # Configuração do GitHub Pages/Jekyll
└── install/
    └── index.html   # Redireciona links antigos para a instalação na página inicial
```

As notas de manutenção e documentos de referência em `Jarvis/`, `memory/` e `install/index.md` são mantidos no repositório, mas excluídos da publicação do GitHub Pages. O conteúdo relevante foi resumido na página inicial; detalhes privados do ambiente não são publicados.

## Manutenção

Edite `index.html`, `styles.css` e `script.js`. O GitHub Pages publica o conteúdo após o push para a branch configurada no repositório. Para testar localmente, abra `index.html` no navegador ou use um servidor estático.

## Fontes oficiais

- [Documentação do OpenClaw](https://docs.openclaw.ai/)
- [Instalação do OpenClaw](https://docs.openclaw.ai/install)
- [Repositório do OpenClaw](https://github.com/openclaw/openclaw)
