# dotfiles

Rice do **KDE Plasma 6** (Arch Linux, Wayland) — tema, layout, widgets e configurações.

## O que já tem

### Painel
- Centralizado (`Fit content` — a largura acompanha os itens e continua no centro)
- Floating
- Sempre visível
- Translúcido com blur (modo `Translucent`)
- Cantos arredondados (raio 12) e fundo charcoal `#1e1e1e` a 82% de opacidade

### Taskbar (Icons-only Task Manager)
- Hover e item ativo com fundo neutro translúcido e cantos arredondados (raio 12)
- Estados especiais: atenção (âmbar), minimizado e progresso
- Normal sem fundo (visual clean)

Tudo isso vem de um Plasma Style próprio e leve: **Rice Charcoal**, gerado a partir
do tema Breeze do sistema (sombras/máscaras herdadas) com nossos SVGs por cima.

## Estrutura

- `theme/build-theme.py` — gera o tema `rice-charcoal` em `~/.local/share/plasma/desktoptheme/`
- `scripts/install-theme.sh` — instala e ativa o tema
- `scripts/apply-panel.sh` — aplica a configuração do painel (detecta o ID do painel)
- `scripts/backup-config.sh` — backup do estado atual do KDE
- `scripts/restore-config.sh` — restaura um backup

## Instalar em outra máquina

Pré-requisitos: Plasma 6, `python3`, `kwriteconfig6`.

```bash
git clone https://github.com/pollotherunner/dotfiles.git
cd dotfiles
./scripts/install-theme.sh --restart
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
