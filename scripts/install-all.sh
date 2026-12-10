#!/usr/bin/env bash
# Instala o rice inteiro numa máquina nova.
# Pré-requisitos (Arch): papirus-icon-theme (extra) e klassy (AUR, opcional).
# Uso: ./scripts/install-all.sh
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "==> [1/8] backup do estado atual"
"$REPO_ROOT/scripts/backup-config.sh"

echo "==> [2/8] Plasma Style Rice Charcoal"
"$REPO_ROOT/scripts/install-theme.sh" --restart

echo "==> [3/8] widgets custom (logo, dots, título)"
"$REPO_ROOT/scripts/install-widgets.sh" --restart

echo "==> [4/8] ícones Papirus-Dark"
"$REPO_ROOT/scripts/install-icons.sh" --restart

echo "==> [5/8] decoração de janelas (Klassy ou fallback Rice)"
"$REPO_ROOT/scripts/install-window-decoration.sh"

echo "==> [6/8] color scheme RiceMono"
"$REPO_ROOT/scripts/install-colorscheme.sh"

echo "==> [7/8] atalhos (Super -> KRunner) e KRunner free-floating"
"$REPO_ROOT/scripts/apply-shortcuts.sh"
"$REPO_ROOT/scripts/apply-krunner.sh"

echo "==> [8/8] painéis (bottom só apps + top bar)"
"$REPO_ROOT/scripts/apply-panel.sh"

echo
echo "Rice instalado. Se o Klassy não estava instalado, o fallback Aurorae Rice foi usado;"
echo "instale com 'yay -S klassy' e rode scripts/install-window-decoration.sh de novo."
