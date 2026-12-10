#!/usr/bin/env bash
# Instala o Plasma Style "Rice Charcoal" e ativa no Plasma.
# Uso: ./scripts/install-theme.sh [--restart]
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

python3 "$REPO_ROOT/theme/build-theme.py"

kwriteconfig6 --file "$HOME/.config/plasmarc" --group Theme --key name rice-charcoal

# invalida caches de tema para recarregar os SVGs
rm -f "$HOME/.cache/plasma_theme_rice-charcoal.kcache" "$HOME/.cache/ksvg-elements"

if [[ "${1:-}" == "--restart" ]]; then
  systemctl --user restart plasma-plasmashell.service
  echo "Tema aplicado e plasmashell reiniciado."
else
  echo "Tema aplicado. Reinicie o plasmashell ou faça logout/login para ver."
fi
