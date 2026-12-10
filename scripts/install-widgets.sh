#!/usr/bin/env bash
# Instala os widgets custom do rice (logo Arch, dots de desktops, título da janela).
# Uso: ./scripts/install-widgets.sh [--restart]
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="$HOME/.local/share/plasma/plasmoids"

mkdir -p "$DEST"
for pkg in "$REPO_ROOT"/plasmoids/*/; do
  name="$(basename "$pkg")"
  rm -rf "$DEST/$name"
  cp -r "$pkg" "$DEST/$name"
  echo "instalado: $name"
done

kbuildsycoca6 >/dev/null 2>&1 || true

if [[ "${1:-}" == "--restart" ]]; then
  systemctl --user restart plasma-plasmashell.service
  echo "Plasmashell reiniciado."
else
  echo "Reinicie o plasmashell para os widgets aparecerem."
fi
