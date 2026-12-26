# joaostack · Neon Haze 2049

Portfólio pessoal em português, com a identidade Blade Runner / Noir original
do site e o ecossistema de configurações desenvolvido com Jarvis (OpenAI).

**Site:** https://joaostack.github.io/

## Páginas

- `/` — apresentação, manifesto e projetos em destaque.
- `/projetos/` — catálogo dos projetos públicos de software e configurações.
- `/setup/` — GNOME Neon Haze 2049, paleta, componentes e instalador.
- `/dotfiles/` — Zsh, Starship, tmux, Fastfetch e atalhos.
- `/neovim/` — configuração modular de IDE, instalação e comandos.
- `/jarvis/` — prompt público original, preservado para leitura e cópia.
- `/jarvis/metacognition/` — skill Metacognition com Markdown original para leitura, cópia e download (`downloads/metacognition.md`).
- `/404.html` — página de erro com navegação.

O site é HTML, CSS e JavaScript estático, sem dependências de runtime ou
analytics. Mantém a paleta âmbar/escura e o fundo geométrico do site anterior,
incluindo a imagem original do desktop Neon Haze nos destaques.

## Desenvolvimento

A estrutura de todas as páginas é gerada pelo script Python (biblioteca padrão).
O GitHub Pages recebe os HTMLs prontos: nenhum build é necessário na hospedagem.

```bash
python3 tools/build.py
python3 tools/build.py --check
python3 -m unittest discover -s tests -v
node --check script.js
node --test tests/copy.test.js
python3 -m http.server 8000
```

Abra http://127.0.0.1:8000/. Edite os conteúdos e componentes em
`tools/build.py`, o prompt público em `content/jarvis-prompt.txt` e o design
compartilhado em `style.css`. O antigo `styles.css` foi mantido no histórico
do projeto, mas não é carregado pelo site.

O sitemap.xml, robots.txt, links canônicos e metadados Open Graph são gerados
junto com as páginas. O objetivo é manter o site simples, acessível e responsivo.

## Repositórios destacados

- [GNOME Neon Haze 2049](https://github.com/joaostack/gnome-neon-haze-2049)
- [Dotfiles Neon Haze](https://github.com/joaostack/dotfiles)
- [joaostack-nvim](https://github.com/joaostack/joaostack-nvim)
- [OrchestraDev](https://github.com/joaostack/OrchestraDev)
- [DockerGo](https://github.com/joaostack/DockerGo)
- [BlogAPI](https://github.com/joaostack/BlogAPI)

Fonte Space Grotesk distribuída sob a SIL Open Font License, com licença
original em `fonts/OFL.txt`. Wallpaper Neon Haze criado em colaboração
com Jarvis e disponibilizado anteriormente no repositório do desktop.
