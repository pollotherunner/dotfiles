# dotfiles

Rice do **KDE Plasma 6** (Arch Linux, Wayland) — tema, layout, widgets e configurações.

## O que tem

### Painel inferior
- Só os apps (sem botão iniciar, sem tray)
- Centralizado (`Fit content` — a largura acompanha os itens e continua no centro)
- **Auto-hide**: aparece quando o mouse encosta na borda inferior
- **Sempre flutuando** (não gruda na borda)
- Altura 50px, cantos discretos (raio **3px**) e gap de 4px nas laterais
- Translúcido com blur e fundo charcoal `#1e1e1e` a 82% de opacidade

### Top bar
- 100% da largura, colada no topo, 30px de altura
- Logo Arch branco na ponta esquerda + bolinhas dos desktops virtuais
- **Título da janela em foco centralizado** (widget custom)
- Bandeja do sistema, relógio e botão de lock/logout à direita
- Sem botão iniciar

### Taskbar (Icons-only Task Manager)
- **Sem fundo de hover/active** — visual totalmente limpo
- **Linha indicadora** embaixo dos apps abertos (mais forte no app ativo, âmbar em atenção)
- Estados especiais: atenção (âmbar), minimizado e progresso

### Ícones
- **Papirus-Dark** aplicado no KDE e no GTK 3/4
- Variantes: `Papirus`, `Papirus-Dark`, `Papirus-Light`
- No Arch: pacote `papirus-icon-theme` (extra); o script baixa do GitHub se faltar

### Janelas
- Decoração **Klassy** (nativa, KDecoration): botões **`- □ ×`** Fluent à direita, título branco, raio **3px** e sem outline
- Hover dos botões sutil (sem quadrados permanentes)
- Fallback no repo: tema Aurorae **Rice** (se o Klassy não estiver instalado)
- No Arch, Klassy vem do AUR: `yay -S klassy`

### Cores
- Color scheme **RiceMono**: monocromático, destaque/accent **branco**
- Seleção branca com texto preto (contraste alto)
- Cores semânticas (erro/sucesso/atenção) preservadas

### Atalhos / KRunner
- **Super (Meta)** → **KRunner** (mesmo motor de busca do menu iniciar: apps, matemática, arquivos etc.)
- KRunner em **free-floating** (janela centralizada)
- Alt+F1 → Application Launcher antigo

## Estrutura

- `theme/build-theme.py` — gera o tema `rice-charcoal` (painel/taskbar)
- `plasmoids/` — widgets custom: logo Arch, dots de desktops, título da janela
- `aurorae/Rice/` — fallback de decoração de janelas (Aurorae)
- `klassy/klassyrc` — config do Klassy (botões Fluent, raio 3, sem outline)
- `krunner/krunnerrc` — KRunner free-floating/centralizado
- `color-schemes/RiceMono.colors` — color scheme monocromático
- `scripts/install-all.sh` — instala tudo em ordem (com backup antes)
- `scripts/install-theme.sh` — Plasma Style
- `scripts/install-widgets.sh` — widgets custom
- `scripts/install-icons.sh` — Papirus-Dark
- `scripts/install-window-decoration.sh` — Klassy ou fallback Rice
- `scripts/install-colorscheme.sh` — RiceMono
- `scripts/apply-shortcuts.sh` — Super → KRunner
- `scripts/apply-krunner.sh` — KRunner free-floating
- `scripts/apply-panel.sh` — monta os painéis (bottom só apps + top bar)
- `scripts/backup-config.sh` — backup do KDE antes de aplicar
- `scripts/restore-config.sh` — restaura um backup

## Migrar para outro PC (Arch)

Pré-requisitos:
```bash
sudo pacman -S papirus-icon-theme
yay -S klassy            # para o titlebar moderno; sem ele cai no fallback Rice
```

Instalação:
```bash
git clone https://github.com/pollotherunner/dotfiles.git
cd dotfiles
./scripts/install-all.sh
```

O `install-all.sh` roda o `backup-config.sh` **antes** de mexer em tudo e depois aplica tema, widgets, ícones, janelas, cores, atalhos/KRunner e painéis.

## Observações sobre migração

- **Wallpaper**: não está no repo (não configuramos wallpaper). Se quiser levar o atual, é só pedir que adiciono em `assets/` + script.
- **Klassy**: é um pacote AUR, não está versionado aqui. Sem ele, o script usa o fallback Aurorae Rice.
- **Papirus-Dark**: pacote do sistema; o script instala no nível do usuário se não encontrar.
- **Relógio/tray da top bar**: o `apply-panel.sh` move o tray/relógio que já existe no painel da máquina de destino. Se a máquina nova tiver configurações diferentes de relógio/itens do tray, ajuste no painel (os widgets são os mesmos).
- **Backups**: ficam em `backups/` (ignorado pelo git). O `install-all.sh` cria um baseline novo na máquina de destino.

## Reverter

```bash
./scripts/restore-config.sh backups/kde-baseline-XXXX.tar.gz
# logout/login para recarregar
```

O restore volta tema, layout, cores e atalhos. O tema custom, os widgets e o Klassy
ficam instalados (desativados), podendo ser removidos depois se quiser.
