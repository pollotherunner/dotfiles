#!/usr/bin/env bash
# Instala e aplica o icon theme Papirus-Dark (KDE + GTK).
# No Arch: sudo pacman -S papirus-icon-theme (extra)
# Sem sudo/repo oficial? Baixa do GitHub e instala em ~/.local/share/icons.
# Uso: ./scripts/install-icons.sh [--restart]
set -euo pipefail

THEME="Papirus-Dark"
REPO="https://github.com/PapirusDevelopmentTeam/papirus-icon-theme.git"

have_theme() {
  [[ -d "/usr/share/icons/$THEME" || -d "$HOME/.local/share/icons/$THEME" ]]
}

if ! have_theme; then
  echo "Papirus não encontrado; baixando do GitHub (nível do usuário)..."
  TMP="$(mktemp -d)"
  trap 'rm -rf "$TMP"' EXIT
  git clone --depth 1 "$REPO" "$TMP/papirus"
  mkdir -p "$HOME/.local/share/icons"
  for t in Papirus Papirus-Dark Papirus-Light; do
    rm -rf "$HOME/.local/share/icons/$t"
    cp -r "$TMP/papirus/$t" "$HOME/.local/share/icons/$t"
    gtk-update-icon-cache -f -t "$HOME/.local/share/icons/$t" >/dev/null 2>&1 || true
  done
fi

kwriteconfig6 --file "$HOME/.config/kdeglobals" --group Icons --key Theme "$THEME"
kwriteconfig6 --file "$HOME/.config/gtk-3.0/settings.ini" --group Settings --key gtk-icon-theme-name "$THEME"
kwriteconfig6 --file "$HOME/.config/gtk-4.0/settings.ini" --group Settings --key gtk-icon-theme-name "$THEME"

echo "Papirus-Dark aplicado (KDE + GTK)."
if [[ "${1:-}" == "--restart" ]]; then
  systemctl --user restart plasma-plasmashell.service
  echo "Plasmashell reiniciado. Apps já abertos podem precisar ser reabertos."
else
  echo "Reinicie o plasmashell (ou faça logout/login) para atualizar os painéis."
fi
