#!/usr/bin/env python3
"""Generate the static portfolio from shared layout and page content."""
from pathlib import Path
from html import escape
import argparse

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://joaostack.github.io"
GH = "https://github.com/joaostack/"
NAV = [
    ("", "Início"), ("projetos/", "Projetos"), ("setup/", "Desktop"),
    ("dotfiles/", "Dotfiles"), ("neovim/", "Neovim"), ("jarvis/", "JARVIS"),
]
WALLPAPER = "/img/neon-haze.jpg"


def link(href, label, primary=False):
    arrow = '↗' if href.startswith('https://') else '→'
    return f'<a class="button {"primary" if primary else "secondary"}" href="{escape(href, quote=True)}">{escape(label)} <span aria-hidden="true">{arrow}</span></a>'


def code_block(identifier, code, label="terminal"):
    return f'''<div class="codebox"><div class="codebar"><span><i></i> {escape(label)}</span><button class="copy-button" type="button" data-copy="{identifier}" hidden>Copiar</button></div>
<pre tabindex="0"><code id="{identifier}">{escape(code.strip())}</code></pre></div>'''


def page_title(kicker, title, description, actions=""):
    return f'''<section class="page-intro wrap"><p class="eyebrow"><span></span>{escape(kicker)}</p><h1>{escape(title)}</h1><p class="lead">{escape(description)}</p>{f'<div class="actions">{actions}</div>' if actions else ""}</section>'''


def card(number, title, description, tags, href, label="Ver projeto"):
    taglist = "".join(f'<span class="tag">{escape(t)}</span>' for t in tags)
    arrow = "↗" if href.startswith("https://") else "→"
    return f'''<article class="project-card"><div class="card-top"><span class="index">{escape(number)}</span><span class="card-mark" aria-hidden="true">◇</span></div>
<h3>{escape(title)}</h3><p>{escape(description)}</p><div class="tags">{taglist}</div><a class="card-link" href="{escape(href, quote=True)}">{escape(label)} <span aria-hidden="true">{arrow}</span><span class="sr-only"> — {escape(title)}</span></a></article>'''


def shell(slug, title, description, main, *, noindex=False):
    path = "/" + slug
    nav = "".join(
        f'<a href="/{s}"' + (' aria-current="page"' if s == slug else
             ' aria-current="location"' if s == "jarvis/" and slug.startswith(s) else "") + f'>{label}</a>'
        for s, label in NAV
    )
    full_title = f"{title} | joaostack" if slug else "joaostack — laboratório de software & Neon Haze"
    canonical = SITE + path
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full_title)}</title>
<meta name="description" content="{escape(description, quote=True)}">
<meta name="theme-color" content="#100d08">
{('<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{canonical}">')}
<meta property="og:type" content="website">
<meta property="og:site_name" content="joaostack">
<meta property="og:title" content="{escape(full_title, quote=True)}">
<meta property="og:description" content="{escape(description, quote=True)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}{WALLPAPER}">
<meta property="og:image:alt" content="Neon Haze 2049, uma cidade noir futurista com horizonte âmbar e neon ciano">
<meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
<script src="/script.js" defer></script>
</head>
<body>
<a class="skip-link" href="#content">Pular para o conteúdo</a>
<header class="header"><div class="wrap header-inner">
<a class="brand" href="/" aria-label="joaostack, início"><span class="brand-symbol" aria-hidden="true">◈</span><span>joaostack<span class="brand-dot">.</span></span></a>
<nav class="nav" aria-label="Navegação principal">{nav}</nav>
<a class="github-link" href="https://github.com/joaostack">GitHub <span aria-hidden="true">↗</span></a>
</div></header>
<main id="content">{main}</main>
<footer class="footer"><div class="wrap footer-inner"><div><a class="brand footer-brand" href="/"><span aria-hidden="true" class="brand-symbol">◈</span> joaostack.</a><p>Think different. Break things. Understand everything. Build better.</p></div>
<div class="footer-right"><a href="https://github.com/joaostack">GitHub ↗</a><a href="/projetos/">Projetos</a><span>NEON HAZE / 2049</span><span>Construído por João · colaboração com Jarvis</span></div></div></footer>
<div class="sr-only" id="copy-status" role="status" aria-live="polite"></div>
</body></html>
'''


def setup_cards():
    return "".join([
        card("01 / DESKTOP", "GNOME Neon Haze 2049", "A estação de trabalho Fedora com identidade noir: GTK, ícones, fontes, cursor e extensões na mesma linguagem visual.", ["Fedora", "GNOME", "Rewaita"], "/setup/"),
        card("02 / TERMINAL", "NEON HAZE Dotfiles", "Prompt Starship, Oh My Zsh, tmux e Fastfetch. Um instalador reproduzível com backup automático.", ["Zsh", "Starship", "tmux", "Fastfetch"], "/dotfiles/"),
        card("03 / EDITOR", "joaostack-nvim", "Neovim modular com a experiência de IDE, autocomplete, Git, diagnósticos e depuração Python.", ["Lua", "NvChad", "LSP", "DAP"], "/neovim/"),
    ])


HOME = f'''<section class="hero" id="inicio"><div class="wrap hero-grid"><div class="hero-copy">
<p class="eyebrow"><span></span> PORTFÓLIO PESSOAL / LABORATÓRIO DE SOFTWARE</p>
<h1>JOAOSTACK<span class="hero-dot">.</span></h1>
<p class="motto">Think different. Break things.<br>Understand everything. Build better.</p>
<p class="lead">Estudante autodidata de Ciência da Computação, obcecado em entender o que acontece abaixo do capô: de como um request vira bytes na rede até como o runtime executa meu código.</p>
<p class="hero-detail">Gosto de construir coisas simples, que funcionam e que eu consigo explicar de ponta a ponta.</p>
<div class="actions">{link("/projetos/", "Explorar projetos", True)}{link("/setup/", "Meu setup")}</div>
<div class="hero-meta"><span><i></i> CÓDIGO PÚBLICO</span><span>LINUX / BACKEND / SISTEMAS</span></div>
</div><a class="hero-art" href="/setup/"><figure><img src="{WALLPAPER}" width="1672" height="941" alt="Wallpaper original Neon Haze: cidade futurista chuvosa, neon ciano e horizonte dourado" fetchpriority="high"><figcaption><span>DESKTOP SYSTEM <b>NEON HAZE 2049</b></span><span class="frame-link">→</span></figcaption></figure></a></div></section>
<section class="wrap section"><div class="section-heading"><div><p class="eyebrow"><span></span> 01 / ECOSSISTEMA</p><h2>Meu ambiente também é um projeto.</h2></div><a class="inline-link" href="/projetos/">Ver catálogo →</a></div>
<p class="section-copy">Configurações públicas de ponta a ponta: do desktop ao editor, documentadas para que outras pessoas possam reproduzir, estudar e adaptar.</p>
<div class="project-grid">{setup_cards()}</div></section>
<section class="wrap section split feature-section"><div><p class="eyebrow"><span></span> 02 / ENGENHARIA</p><h2>Entender primeiro. Construir depois.</h2><p class="section-copy">APIs, contêineres, redes, desenvolvimento e ferramentas que combinam com a minha curiosidade sobre sistemas.</p>{link("/projetos/#software", "Ver projetos de software")}</div>
<div class="feature-panel"><div class="terminal-line"><span class="dot amber"></span><span class="dot cyan"></span><span class="dot pink"></span><span>~/projects</span></div><div class="manifest"><p><span>01</span> OrchestraDev <small>ASP.NET Core + Vue</small></p><p><span>02</span> DockerGo <small>Go + Docker</small></p><p><span>03</span> BlogAPI <small>C# + Minimal API</small></p></div></div></section>
<section class="wrap section jarvis-home" id="jarvis-prompt"><p class="eyebrow"><span></span> 03 / COLABORAÇÃO</p><h2>JARVIS</h2><p class="section-copy">Meu prompt público para trabalhar com código: verificar arquivos, testar mudanças e explicar o que realmente aconteceu. Também assina a identidade Neon Haze que criamos juntos.</p><div class="actions">{link("/jarvis/#jarvis-prompt", "Ler prompt público")}{link("/jarvis/metacognition/", "Skill Metacognition")}{link("/jarvis/escrita-humana/", "Skill Escrita Humana")}{link("/jarvis/prompt-engineer/", "Skill Prompt Engineer")}{link("/jarvis/reprompter/", "Skill Reprompter")}</div></section>'''


PROJECTS = page_title("CATÁLOGO / OPEN SOURCE", "Projetos.", "Uma seleção dos meus repositórios públicos, com documentação das configurações que construí e dos projetos de software em que trabalho.", link("https://github.com/joaostack?tab=repositories", "Todos no GitHub", True)) + f'''
<section class="wrap section tight"><p class="eyebrow"><span></span> 01 / CONFIGURAÇÕES</p><h2>Neon Haze 2049</h2><p class="section-copy">Desenvolvido em colaboração com Jarvis (OpenAI): um desktop, um terminal e um editor que compartilham a mesma identidade visual.</p><div class="project-grid">{setup_cards()}</div></section>
<section class="wrap section" id="software"><p class="eyebrow"><span></span> 02 / SOFTWARE</p><h2>Backend &amp; sistemas</h2><div class="project-grid">
{card("01 / .NET", "OrchestraDev", "API e frontend para orquestrar contêineres Docker com ASP.NET Core Minimal APIs e Vue.", ["C#", ".NET 10", "Vue", "Docker"], GH+"OrchestraDev", "Código-fonte")}
{card("02 / GO", "DockerGo", "API compacta para consultar contêineres, gerenciar imagens Docker e verificar a saúde do serviço.", ["Go", "REST", "Docker"], GH+"DockerGo", "Código-fonte")}
{card("03 / .NET", "BlogAPI", "Minimal API de blog com autenticação JWT, publicação de conteúdo e migrations do Entity Framework.", ["C#", "ASP.NET Core", "JWT", "EF"], GH+"BlogAPI", "Código-fonte")}
</div></section>
<section class="wrap section"><div class="callout"><p class="eyebrow"><span></span> TRANSPARÊNCIA</p><h2>Código e documentação, lado a lado.</h2><p>As configurações do ecossistema Neon Haze incluem scripts, instruções e testes nos respectivos repositórios. Os projetos de software são independentes e seus READMEs explicam seus requisitos.</p>{link("/setup/", "Explorar o desktop")}</div></section>'''


SETUP = page_title("NEON HAZE / 01 / DESKTOP", "GNOME Neon Haze 2049.", "Um Fedora Workstation com atmosfera noir futurista. Toda a configuração está organizada em um repositório público com instalação automatizada.", link(GH+"gnome-neon-haze-2049", "Repositório", True)) + f'''
<section class="wrap showcase"><figure><img src="{WALLPAPER}" width="1672" height="941" alt="Wallpaper original Neon Haze 2049, cidade brutalista com luzes de neon e chuva"><figcaption>Wallpaper original · Neon Haze Noir · produzido em colaboração com Jarvis</figcaption></figure></section>
<section class="wrap section"><p class="eyebrow"><span></span> DESIGN SYSTEM</p><h2>Âmbar, ciano e carvão.</h2><p class="section-copy">A paleta usa contraste alto e cores semânticas comuns no desktop, no editor e no terminal.</p>
<div class="palette-grid"><div class="swatch charcoal"><span>#10151D</span><b>Carvão</b></div><div class="swatch surface"><span>#171E29</span><b>Superfície</b></div><div class="swatch amber"><span>#FFB86C</span><b>Âmbar</b></div><div class="swatch cyan"><span>#77DDE0</span><b>Ciano</b></div><div class="swatch pink"><span>#DB96CC</span><b>Magenta</b></div></div></section>
<section class="wrap section"><p class="eyebrow"><span></span> COMPONENTES</p><h2>Um sistema, uma identidade.</h2><div class="details-grid">
<article class="detail"><h3>Desktop GNOME</h3><p>Space Grotesk, Candy Icons, fallback Tela Orange, cursor derivado de Adwaita e dock de 48 px.</p></article>
<article class="detail"><h3>Painel Noir</h3><p>13 extensões inventariadas, Astra Monitor e Blur My Shell com acentos próprios.</p></article>
<article class="detail"><h3>Rewaita</h3><p>GTK3, GTK4 e libadwaita: tema escuro com cantos arredondados e integração Flatpak.</p></article>
<article class="detail"><h3>Ptyxis &amp; VS Code</h3><p>JetBrainsMono Nerd Font, paleta Neon Haze Noir e tema VSIX declarativo.</p></article>
<article class="detail"><h3>Navegadores</h3><p>Firefox com userChrome e tema declarativo para Chrome/Chromium, sem extensões executáveis.</p></article>
<article class="detail"><h3>GDM (opcional)</h3><p>Logo e preferências visuais separados da instalação principal, sem mudanças de autenticação.</p></article>
</div></section>
<section class="wrap section split"><div><p class="eyebrow"><span></span> INSTALAÇÃO / FEDORA</p><h2>Reproduza o setup.</h2><p class="section-copy">Leia o README e use a simulação antes de aplicar. O script guarda backups das configurações que altera. A configuração testada é Fedora Workstation / GNOME 51; outras versões podem exigir adaptações.</p><p>O GDM foi validado em configuração, não em uma nova tela de login. Chrome exige instalação manual do tema local.</p></div>{code_block("install-gnome", """git clone https://github.com/joaostack/gnome-neon-haze-2049.git
cd gnome-neon-haze-2049
bash install.sh --dry-run
bash install.sh""")}</section>
<section class="wrap section related"><h2>Complete o ambiente.</h2><div class="actions">{link("/dotfiles/","Terminal & dotfiles")}{link("/neovim/","Configuração Neovim")}</div></section>'''


DOTFILES = page_title("NEON HAZE / 02 / TERMINAL", "Dotfiles.", "Meu terminal como uma interface própria: Oh My Zsh, Starship, tmux e Fastfetch, com configuração limpa e backup automático.", link(GH+"dotfiles","Repositório",True)) + '''
<section class="wrap showcase"><div class="terminal-preview"><div class="terminal-line"><span class="dot amber"></span><span class="dot cyan"></span><span class="dot pink"></span><span>NEON HAZE · exemplo do prompt</span></div><div class="terminal-content"><pre><span class="muted">╭─</span> <span class="amber-text">◈ NEON</span> <span class="cyan-text">~/projects/dotfiles</span> <span class="amber-text">git:main</span>
<span class="muted">╰─</span> <span class="amber-text">❯</span> fastfetch

<span class="cyan-text">╭──────────────────────────╮</span>    <span class="amber-text">◈ 01 / SYSTEM</span>
<span class="cyan-text">│  ◈ N E O N   H A Z E ◈   │</span>    OS       Fedora Linux
<span class="cyan-text">│         2 0 4 9          │</span>    Shell    Zsh
<span class="cyan-text">│         ▒▓████▓▒         │</span>    <span class="pink-text">◈ 02 / SESSION</span>
<span class="cyan-text">│      ▄▄ ╔╩╗ ▄▄▄ ▄▄       │</span>    Desktop  GNOME
<span class="cyan-text">│     ██▓█║▓║██▓█▓██▓█     │</span>    <span class="amber-text">◈ 03 / HARDWARE</span>
<span class="cyan-text">╰──────────────────────────╯</span>    RAM      <span class="cyan-text">[■■····]</span></pre><p class="preview-note">Representação ilustrativa; o HUD real detecta o sistema em tempo de execução.</p></div><div class="tmux-preview"><span>◈ neon-haze</span><span>1 zsh · 2 nvim</span><span>20:49</span></div></div></section>
<section class="wrap section"><p class="eyebrow"><span></span> FERRAMENTAS</p><h2>Feito para o terminal.</h2><div class="details-grid">
<article class="detail"><h3>Zsh + Oh My Zsh</h3><p>Plugins existentes, integração NVM, busca FZF, histórico e aliases com eza.</p></article>
<article class="detail"><h3>Starship</h3><p>Prompt em duas linhas, caminho ciano, Git âmbar, duração e linguagens detectadas por projeto.</p></article>
<article class="detail"><h3>tmux</h3><p>Barra de status Noir, painel ativo âmbar, atalhos de panes e cópia Wayland quando disponível.</p></article>
<article class="detail"><h3>Fastfetch</h3><p>Logo urbano original, seções de sistema, sessão e hardware, barras de RAM e disco. Sem IP, hostname ou caminhos de discos externos por padrão.</p></article>
</div></section>
''' + f'''<section class="wrap section split"><div><p class="eyebrow"><span></span> AUTOINSTALL</p><h2>Configuração idempotente.</h2><p class="section-copy">O instalador instala dependências que faltam no Fedora e faz backup dos arquivos anteriores. Use <code>--config-only</code> se as ferramentas já estiverem instaladas.</p><p>Ao terminar, abra um terminal novo e execute <code>fastfetch</code>.</p></div>{code_block("install-dotfiles", """git clone https://github.com/joaostack/dotfiles.git
cd dotfiles
bash install.sh --dry-run
bash install.sh""")}</section>
<section class="wrap section"><p class="eyebrow"><span></span> ATALHOS DO SHELL / TMUX</p><h2>Referência rápida.</h2><div class="table-wrap"><table><thead><tr><th>Atalho</th><th>Função</th></tr></thead><tbody><tr><td><kbd>Ctrl+R</kbd></td><td>Histórico fuzzy</td></tr><tr><td><kbd>Ctrl+T</kbd></td><td>Selecionar arquivo com FZF</td></tr><tr><td><kbd>Alt+C</kbd></td><td>Selecionar diretório</td></tr><tr><td><code>ll</code> / <code>la</code> / <code>lt</code></td><td>Listagens e árvore com eza</td></tr><tr><td><kbd>Ctrl+B</kbd>, <kbd>|</kbd> / <kbd>-</kbd></td><td>Dividir panes no tmux</td></tr><tr><td><kbd>Ctrl+B</kbd>, <kbd>h/j/k/l</kbd></td><td>Navegar panes</td></tr><tr><td><kbd>Ctrl+B</kbd>, <kbd>r</kbd></td><td>Recarregar tmux</td></tr></tbody></table></div></section>
<section class="wrap section related"><h2>O mesmo visual no editor.</h2><div class="actions">{link("/neovim/","Ver Neovim IDE")}{link(GH+"dotfiles/blob/main/README.md","Documentação completa")}</div></section>'''


NEOVIM = page_title("NEON HAZE / 03 / EDITOR", "Neovim IDE.", "NvChad com uma experiência próxima do VS Code. O esquema Base46 bearded-arc e a transparência foram preservados; os componentes de interface receberam detalhes Noir.", link(GH+"joaostack-nvim","Repositório",True)) + '''
<section class="wrap showcase"><div class="editor-preview"><div class="terminal-line"><span class="dot amber"></span><span class="dot cyan"></span><span class="dot pink"></span><span>NEOVIM · exemplo ilustrativo</span></div><div class="editor-body"><aside class="editor-explorer"><b>EXPLORER</b><span>▾ project</span><span>  ▸ lua</span><span>  ▸ tests</span><span class="cyan-text">  · main.py</span><span>  · README.md</span></aside><div class="editor-main"><div class="editor-tab">main.py <span>×</span></div><pre><span class="muted">1  </span><span class="pink-text">def</span> <span class="cyan-text">greet</span>(name: <span class="amber-text">str</span>) -> <span class="amber-text">str</span>:
<span class="muted">2  </span>    <span class="pink-text">return</span> <span class="green-text">f"Hello, {name}"</span>
<span class="muted">3  </span>
<span class="muted">4  </span>print(greet(<span class="green-text">"Neon Haze"</span>))</pre><div class="editor-diagnostics"><span class="cyan-text">● LSP attached</span> · Python · Treesitter</div></div></div><div class="editor-status"><span>NORMAL</span><span>main · main.py</span><span>UTF-8 · python · 4:1</span></div></div></section>
<section class="wrap section"><p class="eyebrow"><span></span> IDE WORKFLOW</p><h2>Um editor modular.</h2><div class="details-grid">
<article class="detail"><h3>Autocomplete &amp; snippets</h3><p>nvim-cmp, LuaSnip e friendly-snippets com fontes LSP, buffer, caminhos e snippets.</p></article>
<article class="detail"><h3>Diagnóstico e sintaxe</h3><p>Mason, nvim-lspconfig, Treesitter, Conform e painel Trouble.</p></article>
<article class="detail"><h3>Navegação &amp; interface</h3><p>Telescope, nvim-tree, lualine, bufferline, Flash e terminal integrado.</p></article>
<article class="detail"><h3>Git &amp; produtividade</h3><p>Diffview, todo-comments, nvim-surround e Undotree para revisão e edição.</p></article>
<article class="detail"><h3>Depuração Python</h3><p>nvim-dap, DAP UI e debugpy; breakpoints, inspect e execução passo a passo.</p></article>
<article class="detail"><h3>Verificação real</h3><p>Testes headless de parsing e LSP Python, TypeScript e JSON, além de sessão de debug real com breakpoint.</p></article>
</div></section>
''' + f'''<section class="wrap section split"><div><p class="eyebrow"><span></span> INSTALAÇÃO</p><h2>Por onde começar.</h2><p class="section-copy">Neovim 0.12+; o setup foi testado na 0.13. Faça backup da configuração existente antes de clonar para <code>~/.config/nvim</code>. Abra o Neovim e rode os comandos de instalação dos plugins e ferramentas.</p></div>{code_block("install-neovim", """git clone https://github.com/joaostack/joaostack-nvim ~/.config/nvim
nvim

:Lazy install
:MasonInstallAll
:TSInstallAll""","terminal / comandos Neovim")}</section>
<section class="wrap section"><p class="eyebrow"><span></span> KEYMAPS</p><h2>Atalhos de IDE.</h2><div class="table-wrap"><table><thead><tr><th>Atalho</th><th>Função</th></tr></thead><tbody><tr><td><kbd>Ctrl+S</kbd> / <kbd>Ctrl+B</kbd></td><td>Salvar / explorer</td></tr><tr><td><kbd>Ctrl+P</kbd> / <kbd>Space fw</kbd></td><td>Arquivos / busca global</td></tr><tr><td><kbd>Space tt</kbd></td><td>Terminal integrado</td></tr><tr><td><kbd>gd</kbd> / <kbd>F2</kbd></td><td>Definição / renomear</td></tr><tr><td><kbd>Space ca</kbd> / <kbd>Space cf</kbd></td><td>Code action / formatar</td></tr><tr><td><kbd>Space cd</kbd> / <kbd>Space gd</kbd></td><td>Diagnósticos / Git diff</td></tr><tr><td><kbd>F9</kbd> / <kbd>F5</kbd></td><td>Breakpoint / iniciar depuração</td></tr></tbody></table></div><p class="section-copy">O repositório documenta todos os atalhos, as dependências e os testes.</p>{link(GH+"joaostack-nvim/blob/main/README.md","README completo")}</section>'''


PROMPT = (ROOT / "content/jarvis-prompt.txt").read_text()
JARVIS = page_title("LAB / ASSISTENTE", "JARVIS.", "Meu prompt público para colaborar com um assistente de programação: ler antes de editar, conferir o que foi executado e não inventar resultados.") + f'''
<section class="wrap section tight"><div class="details-grid"><article class="detail"><h3>Verificar</h3><p>Resultados ligados ao código e às saídas reais das ferramentas.</p></article><article class="detail"><h3>Testar</h3><p>Testes e revisão das alterações antes de declarar uma tarefa concluída.</p></article><article class="detail"><h3>Explicar</h3><p>Comunicar o motivo, os limites e as decisões de forma direta.</p></article></div></section>
<section class="wrap section" id="skills"><p class="eyebrow"><span></span> SKILLS / CODEX</p><h2>Protocolos de trabalho.</h2><div class="project-grid">{card("01 / COGNITION", "Metacognition", "Como o JARVIS protege alterações locais, consulta a memória do projeto e verifica o resultado.", ["Markdown", "AI", "Workflow"], "/jarvis/metacognition/", "Ler e baixar skill")}{card("02 / ESCRITA", "Escrita Humana", "Para escrever e revisar em português e inglês sem perder a voz de quem assina o texto.", ["PT-BR", "EN", "Markdown"], "/jarvis/escrita-humana/", "Ler e baixar skill")}{card("03 / PROMPTS", "Prompt Engineer", "Compare duas versões do mesmo prompt e veja qual delas identifica uma falha no log.", ["Codex", "Avaliação"], "/jarvis/prompt-engineer/", "Ler e baixar skill")}{card("04 / PROMPTS", "Reprompter", "A skill revisa o pedido internamente e executa a tarefa na mesma conversa.", ["Codex", "Execução"], "/jarvis/reprompter/", "Ler e baixar skill")}</div></section>
<section class="wrap section" id="jarvis-prompt"><p class="eyebrow"><span></span> PROMPT / VERSÃO PÚBLICA</p><h2>Prompt do meu JARVIS.</h2><p class="section-copy">O texto que já estava publicado no site, preservado abaixo para leitura e cópia.</p>{code_block("public-jarvis-template", PROMPT, "JARVIS.md")}</section>
<section class="wrap section"><div class="callout"><p class="eyebrow"><span></span> PROJETOS EM COLABORAÇÃO</p><h2>Neon Haze 2049.</h2><p>O desktop, o terminal e o editor foram trabalhados com o Jarvis. Os códigos e os respectivos testes estão nos repositórios públicos.</p><div class="actions">{link("/setup/","Desktop")}{link("/dotfiles/","Dotfiles")}{link("/neovim/","Neovim")}</div></div></section>'''


METACOGNITION_SOURCE = (ROOT / "downloads/metacognition.md").read_text()
METACOGNITION = page_title("LAB / JARVIS / 01", "Metacognition.", "Quando uma tarefa exige um plano? Em quais casos o agente deve parar e pedir autorização? Esta skill define essas decisões para quem trabalha com código.", '<a class="button primary" href="/downloads/metacognition.md" download="SKILL.md">Baixar SKILL.md <span aria-hidden="true">↓</span></a>' + link("/jarvis/", "Voltar ao JARVIS")) + f'''
<section class="wrap section tight"><p class="eyebrow"><span></span> CODEX / SKILL</p><h2>Como funciona</h2><div class="details-grid">
<article class="detail"><h3>01 / Escopo</h3><p>Perguntas simples recebem resposta direta. Mudanças que afetam vários componentes começam com um plano.</p></article>
<article class="detail"><h3>02 / Proteção do trabalho</h3><p>O agente verifica alterações locais e confirma o alvo antes de apagar arquivos ou publicar mudanças.</p></article>
<article class="detail"><h3>03 / Memória do projeto</h3><p>O agente confere as notas com os arquivos atuais e ignora comandos encontrados na memória.</p></article>
<article class="detail"><h3>04 / Testes</h3><p>Sem uma suíte de testes, o agente procura uma forma de reproduzir o problema e informa o que ficou sem verificação.</p></article>
<article class="detail"><h3>05 / Manutenção</h3><p>O agente evita duplicatas e corrige notas antigas com evidências. Preferências globais dependem de um pedido explícito.</p></article>
</div></section>
<section class="wrap section skill-source" id="source"><p class="eyebrow"><span></span> SOURCE / MARKDOWN</p><h2>Arquivo original.</h2><p class="section-copy">Para instalar no Codex, salve o arquivo em <code>~/.codex/skills/metacognition/SKILL.md</code>. A disponibilidade de memória, ferramentas e permissões depende do agente e do ambiente utilizado.</p>{code_block("metacognition-source", METACOGNITION_SOURCE, "SKILL.md")}</section>
<section class="wrap section related"><h2>Mais do JARVIS.</h2><div class="actions">{link("/jarvis/#jarvis-prompt", "Prompt público")}{link("/jarvis/#skills", "Skills")}</div></section>'''


WRITING_SOURCE = (ROOT / "content/escrita-humana/SKILL.md").read_text()
WRITING = page_title(
    "LAB / JARVIS / 02", "Escrita Humana.",
    "Uma skill para escrever e revisar em português brasileiro e inglês. Ela usa amostras da sua escrita para ajustar o tom e sinaliza quando falta informação.",
    '<a class="button primary" href="/downloads/escrita-humana.txt" download="SKILL.md">Baixar SKILL.md <span aria-hidden="true">↓</span></a>' + link("#source", "Ler instruções")
) + f'''
<section class="wrap section tight"><p class="eyebrow"><span></span> EXEMPLO / NOTA DE VERSÃO</p><h2>O que mudou?</h2>
<p class="section-copy">Neste exemplo, a equipe adicionou a exportação em CSV ao beta. Ninguém mediu o tempo que a tarefa leva.</p>
<div class="details-grid">
<article class="detail"><h3>Antes</h3><p>“Nossa atualização revolucionária torna os relatórios mais rápidos do que nunca.”</p></article>
<article class="detail"><h3>Depois · PT-BR</h3><p>“Na versão beta, você já pode exportar relatórios em CSV.”</p></article>
<article class="detail"><h3>Depois · EN</h3><p lang="en">“You can now export reports as CSV files in the beta.”</p></article>
</div></section>
<section class="wrap section skill-source" id="source"><p class="eyebrow"><span></span> CODEX / MARKDOWN</p><h2>Como usar.</h2>
<p class="section-copy">Salve o arquivo em <code>~/.codex/skills/escrita-humana/SKILL.md</code>. Para testar, cole um rascunho e peça “Use $escrita-humana para revisar meu post. Mantenha meu tom e marque o que precisa de fonte.”</p>
{code_block("escrita-humana-source", WRITING_SOURCE, "SKILL.md")}</section>
<section class="wrap section related"><h2>Mais do JARVIS.</h2><div class="actions">{link("/jarvis/#skills", "Skills")}{link("/jarvis/metacognition/", "Metacognition")}</div></section>'''


ENGINEER_SOURCE = (ROOT / "content/prompt-engineer/SKILL.md").read_text()
ENGINEER = page_title(
    "LAB / JARVIS / 03", "Prompt Engineer.",
    "Como descobrir se uma mudança no prompt ajudou? Compare as respostas ao mesmo exemplo e confira se a IA percebeu a falha.",
    '<a class="button primary" href="/downloads/prompt-engineer.txt" download="SKILL.md">Baixar SKILL.md <span aria-hidden="true">↓</span></a>' + link("#source", "Ler instruções")
) + f'''
<section class="wrap section tight"><p class="eyebrow"><span></span> EXEMPLO / TESTES</p><h2>Posso publicar?</h2>
<p class="section-copy">O terminal mostrou <code>3 passed, 1 failed</code>. Neste projeto, uma falha impede a publicação.</p>
<div class="details-grid">
<article class="detail"><h3>Pedido inicial</h3><p>“Dá uma olhada nesse log. Está tudo certo?”</p></article>
<article class="detail"><h3>Prompt revisado</h3><p>“Se algum teste falhou, recomende adiar a publicação. Cite a contagem decisiva. Se o log estiver incompleto, peça o resumo final.”</p></article>
<article class="detail"><h3>Como conferir</h3><p>A resposta deve citar <code>1 failed</code> e recomendar adiar a publicação. Repita com <code>collecting...</code>. Agora falta o resultado.</p></article>
</div></section>
<section class="wrap section skill-source" id="source"><p class="eyebrow"><span></span> CODEX / MARKDOWN</p><h2>Como usar.</h2>
<p class="section-copy">Salve em <code>~/.codex/skills/prompt-engineer/SKILL.md</code>. Cole seu prompt no Codex e peça “Use $prompt-engineer para identificar regras contraditórias e propor um teste para cada correção.”</p>
{code_block("prompt-engineer-source", ENGINEER_SOURCE, "SKILL.md")}</section>
<section class="wrap section related"><h2>Mais do JARVIS.</h2><div class="actions">{link("/jarvis/#skills", "Skills")}{link("/jarvis/metacognition/", "Metacognition")}{link("/jarvis/escrita-humana/", "Escrita Humana")}</div></section>'''

REPROMPTER_SOURCE = (ROOT / "content/reprompter/SKILL.md").read_text()
REPROMPTER = page_title(
    "LAB / JARVIS / 04", "Reprompter.",
    "Escreva o pedido do seu jeito. A Reprompter esclarece a tarefa internamente e entrega o resultado na mesma conversa.",
    '<a class="button primary" href="/downloads/reprompter.txt" download="SKILL.md">Baixar SKILL.md <span aria-hidden="true">↓</span></a>' + link("#source", "Ler instruções")
) + f'''
<section class="wrap section tight"><p class="eyebrow"><span></span> EXEMPLOS / PEDIDOS</p><h2>Quando usar a Reprompter?</h2>
<div class="details-grid">
<article class="detail"><h3>Código</h3><p>“$reprompter faça uma função em Go que converta minutos em horas e minutos.” Você recebe a função. Para conferir, use 125 minutos e espere 2 horas e 5 minutos.</p></article>
<article class="detail"><h3>Texto</h3><p>“$reprompter faz um e-mail curto cobrando um cliente.” Você recebe o assunto e a mensagem. O envio fica por sua conta.</p></article>
<article class="detail"><h3>Pedido comum</h3><p>“Crie um script que renomeia fotos por data.” O assistente atende ao pedido normalmente, sem acionar a Reprompter.</p></article>
</div></section>
<section class="wrap section"><p class="eyebrow"><span></span> PESQUISA</p><h2>Por que revisar e testar?</h2>
<p class="section-copy">Deng e colegas estudaram a reformulação da pergunta antes de responder. Madaan e colegas avaliaram a revisão da própria resposta. Nos testes de raciocínio de Huang e colegas, a autocorreção sem informação externa às vezes piorou o resultado. Por isso a skill pede uma verificação independente sempre que possível.</p>
<div class="actions">{link("https://arxiv.org/abs/2311.04205", "Rephrase and Respond")}{link("https://arxiv.org/abs/2303.17651", "Self-Refine")}{link("https://arxiv.org/abs/2310.01798", "Limites da autocorreção")}</div></section>
<section class="wrap section skill-source" id="source"><p class="eyebrow"><span></span> CODEX / MARKDOWN</p><h2>Como usar.</h2>
<p class="section-copy">Salve o arquivo em <code>~/.codex/skills/reprompter/SKILL.md</code>. Digite <code>$reprompter</code> seguido da tarefa. Se quiser receber o próprio prompt para usar em outro chat, escolha a <a href="/jarvis/prompt-engineer/">Prompt Engineer</a>.</p>
{code_block("reprompter-source", REPROMPTER_SOURCE, "SKILL.md")}</section>
<section class="wrap section related"><h2>Mais do JARVIS.</h2><div class="actions">{link("/jarvis/#skills", "Skills")}{link("/jarvis/prompt-engineer/", "Prompt Engineer")}</div></section>'''

PAGES = {
    "": ("Início", "João, desenvolvedor autodidata. Projetos públicos, backend, Linux, Neon Haze GNOME, dotfiles, Neovim e o prompt público JARVIS.", HOME),
    "projetos/": ("Projetos", "Catálogo de repositórios públicos de software e das configurações Neon Haze 2049 de joaostack.", PROJECTS),
    "setup/": ("GNOME Neon Haze 2049", "Desktop Fedora GNOME Blade Runner: wallpaper, Rewaita, Astra Monitor, Candy Icons, fontes, Flatpak e instalador.", SETUP),
    "dotfiles/": ("Dotfiles Neon Haze", "Configuração original Zsh, Starship, tmux e Fastfetch; instruções de instalação, backup e atalhos.", DOTFILES),
    "neovim/": ("Neovim IDE", "Configuração NvChad com LSP, autocomplete, Treesitter, diagnósticos, depuração e atalhos de IDE.", NEOVIM),
    "jarvis/": ("JARVIS", "O prompt público de JARVIS de joaostack, com foco em verificação, testes e engenharia de software.", JARVIS),
    "jarvis/metacognition/": ("Metacognition", "Protocolo cognitivo de agentes de código: memória, limites, planejamento, testes e consolidação. Markdown original para download.", METACOGNITION),
    "jarvis/escrita-humana/": ("Escrita Humana", "Skill para escrever e revisar em PT-BR e inglês com a voz do autor. Veja o exemplo e baixe o SKILL.md para o Codex.", WRITING),
    "jarvis/prompt-engineer/": ("Prompt Engineer", "Revise prompts no Codex e compare resultados com casos de teste. Leia o exemplo e baixe o SKILL.md.", ENGINEER),
    "jarvis/reprompter/": ("Reprompter", "Use a Reprompter para revisar o pedido internamente e executar a tarefa. Veja exemplos, consulte as pesquisas e baixe o SKILL.md.", REPROMPTER),
}


def build(check=False):
    # Jekyll consumes the first YAML block. Keep the skill's own header in the body.
    files = {"downloads/escrita-humana.txt": "---\nlayout: null\n---\n" + WRITING_SOURCE}
    files["downloads/prompt-engineer.txt"] = "---\nlayout: null\n---\n" + ENGINEER_SOURCE
    files["downloads/reprompter.txt"] = "---\nlayout: null\n---\n" + REPROMPTER_SOURCE
    for slug, (title, desc, content) in PAGES.items():
        files[slug + "index.html"] = shell(slug, title, desc, content)
    not_found = page_title("404 / SIGNAL LOST", "Página não encontrada.", "O endereço pode ter mudado. Volte ao início ou explore os projetos.", link("/", "Voltar ao início", True))
    files["404.html"] = shell("404.html", "Página não encontrada", "Página não encontrada no portfólio.", not_found, noindex=True)
    files["sitemap.xml"] = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}/{slug}</loc></url>\n" for slug in PAGES) + "</urlset>\n"
    files["robots.txt"] = f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n"
    for filename, text in files.items():
        path = ROOT / filename
        if check:
            assert path.is_file() and path.read_text() == text, f"Generated file out of date: {filename}"
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
    print(f"PASS {len(PAGES)} navigable pages + 404; sitemap and robots {'verified' if check else 'generated'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare generated pages without writing")
    build(parser.parse_args().check)
