#!/usr/bin/env bash
# Instala e aplica o color scheme RiceMono (destaque branco, monocromático).
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="$HOME/.local/share/color-schemes"

mkdir -p "$DEST"
cp "$REPO_ROOT/color-schemes/RiceMono.colors" "$DEST/RiceMono.colors"

if command -v plasma-apply-colorscheme >/dev/null 2>&1; then
  plasma-apply-colorscheme RiceMono >/dev/null 2>&1 || true
else
  kwriteconfig6 --file "$HOME/.config/kdeglobals" --group General --key ColorScheme RiceMono
fi

# Destaque/accent branco
kwriteconfig6 --file "$HOME/.config/kdeglobals" --group General --key AccentColor "255,255,255"
kwriteconfig6 --file "$HOME/.config/kdeglobals" --group General --key LastUsedCustomAccentColor "255,255,255"

echo "Color scheme RiceMono aplicado (accent branco)."
