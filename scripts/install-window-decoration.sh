#!/usr/bin/env bash
# Aplica a decoração de janelas do rice.
# Preferência: Klassy (botões Fluent - □ ×, raio 6, sem outline).
# Fallback: tema Aurorae Rice incluído no repo.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
KLASSY_PLUGIN="$(ls /usr/lib/qt6/plugins/org.kde.kdecoration3/*klassy*.so 2>/dev/null | head -1 || true)"

if [[ -n "$KLASSY_PLUGIN" ]]; then
  mkdir -p "$HOME/.config/klassy"
  cp "$REPO_ROOT/klassy/klassyrc" "$HOME/.config/klassy/klassyrc"

  kwriteconfig6 --file "$HOME/.config/kwinrc" --group org.kde.kdecoration2 --key library org.kde.klassy
  kwriteconfig6 --file "$HOME/.config/kwinrc" --group org.kde.kdecoration2 --key theme ""
  kwriteconfig6 --file "$HOME/.config/kwinrc" --group org.kde.kdecoration2 --key buttonsOnLeft ""
  kwriteconfig6 --file "$HOME/.config/kwinrc" --group org.kde.kdecoration2 --key buttonsOnRight IAX

  qdbus6 org.kde.KWin /KWin org.kde.KWin.reconfigure 2>/dev/null || true
  echo "Decoração Klassy aplicada (botões Fluent - □ × à direita, raio 6, sem outline)."
  exit 0
fi

# ---------- fallback: Aurorae Rice ----------
DEST="$HOME/.local/share/aurorae/themes/Rice"
mkdir -p "$HOME/.local/share/aurorae/themes"
rm -rf "$DEST"
cp -r "$REPO_ROOT/aurorae/Rice" "$DEST"

kwriteconfig6 --file "$HOME/.config/kwinrc" --group org.kde.kdecoration2 --key library org.kde.kwin.aurorae
kwriteconfig6 --file "$HOME/.config/kwinrc" --group org.kde.kdecoration2 --key theme Rice
kwriteconfig6 --file "$HOME/.config/kwinrc" --group org.kde.kdecoration2 --key buttonsOnLeft ""
kwriteconfig6 --file "$HOME/.config/kwinrc" --group org.kde.kdecoration2 --key buttonsOnRight IAX

qdbus6 org.kde.KWin /KWin org.kde.KWin.reconfigure 2>/dev/null || true
echo "Klassy não encontrado; apliquei o fallback Aurorae Rice."
echo "Para o titlebar moderno: yay -S klassy (AUR) e rode este script novamente."
