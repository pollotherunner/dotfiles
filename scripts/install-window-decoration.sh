#!/usr/bin/env bash
# Instala e aplica a decoração de janelas Rice (Aurorae).
# Botões - □ × no estilo Windows, título branco e sem outline.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="$HOME/.local/share/aurorae/themes/Rice"

mkdir -p "$HOME/.local/share/aurorae/themes"
rm -rf "$DEST"
cp -r "$REPO_ROOT/aurorae/Rice" "$DEST"

kwriteconfig6 --file "$HOME/.config/kwinrc" --group org.kde.kdecoration2 --key library org.kde.kwin.aurorae
kwriteconfig6 --file "$HOME/.config/kwinrc" --group org.kde.kdecoration2 --key theme Rice
kwriteconfig6 --file "$HOME/.config/kwinrc" --group org.kde.kdecoration2 --key buttonsOnLeft ""
kwriteconfig6 --file "$HOME/.config/kwinrc" --group org.kde.kdecoration2 --key buttonsOnRight IAX

qdbus6 org.kde.KWin /KWin org.kde.KWin.reconfigure 2>/dev/null || true
echo "Decoração Rice aplicada (botões - □ × à direita)."
