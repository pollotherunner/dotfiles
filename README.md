# dotfiles

Rice do **KDE Plasma 6** (Arch Linux, Wayland) — tema, layout, widgets e configurações.

## O que já tem

### Painel inferior
- Só os apps (sem botão iniciar, sem tray)
- Centralizado (`Fit content` — a largura acompanha os itens e continua no centro)
- **Sempre flutuando** (modo "Windows go below": janelas passam por baixo, o painel nunca gruda na borda)
- Translúcido com blur (modo `Translucent`)
- Cantos arredondados discretos (raio 10) e fundo charcoal `#1e1e1e` a 82% de opacidade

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

Tudo isso vem de um Plasma Style próprio e leve: **Rice Charcoal**, gerado a partir
do tema Breeze do sistema (sombras/máscaras herdadas) com nossos SVGs por cima.

### Ícones
- **Papirus-Dark** (variante dark do Papirus) — aplicado no KDE e no GTK 3/4
- Variantes disponíveis: `Papirus` (base), `Papirus-Dark`, `Papirus-Light`
- No Arch vem do pacote oficial `papirus-icon-theme` (extra)

## Estrutura

- `theme/build-theme.py` — gera o tema `rice-charcoal` em `~/.local/share/plasma/desktoptheme/`
- `plasmoids/` — widgets custom: logo Arch, dots de desktops, título da janela
- `scripts/install-theme.sh` — instala e ativa o tema
- `scripts/install-widgets.sh` — instala os widgets custom
- `scripts/install-icons.sh` — instala e aplica o Papirus-Dark
- `scripts/apply-panel.sh` — monta o layout: painel inferior só apps + top bar full-width (detecta/cria os painéis via scripting do Plasma)
- `scripts/backup-config.sh` — backup do estado atual do KDE
- `scripts/restore-config.sh` — restaura um backup

## Instalar em outra máquina

Pré-requisitos: Plasma 6, `python3`, `kwriteconfig6`.

```bash
git clone https://github.com/pollotherunner/dotfiles.git
cd dotfiles
./scripts/install-theme.sh --restart
./scripts/install-widgets.sh --restart
./scripts/install-icons.sh --restart
./scripts/apply-panel.sh
```

## Reverter

O backup tira uma "foto" dos configs do KDE antes do rice:

```bash
./scripts/backup-config.sh                 # antes de aplicar
./scripts/restore-config.sh backups/kde-baseline-XXXX.tar.gz
# logout/login para recarregar
```

O restore volta tema do painel, layout e atalhos. O tema custom fica na pasta
`~/.local/share/plasma/desktoptheme/rice-charcoal` (pode apagar se quiser):
`rm -rf ~/.local/share/plasma/desktoptheme/rice-charcoal`.
