#!/usr/bin/env bash
# Backup do estado atual do KDE Plasma (baseline antes do rice).
# Uso: ./scripts/backup-config.sh [pasta-destino]
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="${1:-$REPO_ROOT/backups}"
STAMP="$(date +%Y%m%d-%H%M%S)"
OUT="$DEST/kde-baseline-$STAMP.tar.gz"

# Configs relevantes pra aparência/layout do Plasma + apps do rice.
# Paths relativos a $HOME. O que não existir é ignorado.
ITEMS=(
  .config/kdeglobals
  .config/plasmarc
  .config/plasmashellrc
  .config/plasma-org.kde.plasma.desktop-appletsrc
  .config/kwinrc
  .config/kwinrulesrc
  .config/kglobalshortcutsrc
  .config/kcminputrc
  .config/breezerc
  .config/darklyrc
  .config/konsolerc
  .config/katerc
  .config/dolphinrc
  .config/gtk-3.0
  .config/gtk-4.0
  .config/xsettingsd
  .config/Kvantum
  .config/fontconfig
  .local/share/color-schemes
  .local/share/konsole
  .local/share/plasma
  .local/share/kwin
  .local/share/wallpapers
)

mkdir -p "$DEST"

EXISTING=()
for item in "${ITEMS[@]}"; do
  [ -e "$HOME/$item" ] && EXISTING+=("$item")
done

tar -czf "$OUT" -C "$HOME" "${EXISTING[@]}"

echo "Backup criado: $OUT"
echo "Tamanho: $(du -h "$OUT" | cut -f1)"
echo "Itens incluídos: ${#EXISTING[@]}"
