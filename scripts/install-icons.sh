#!/usr/bin/env bash
# Instala e aplica o icon theme Kora (nível do usuário, sem sudo).
# Repo: https://github.com/bikass/kora
# Alternativa no Arch: yay -S kora-icon-theme
# Uso: ./scripts/install-icons.sh [--restart]
set -euo pipefail

KORA_REPO="https://github.com/bikass/kora.git"
KORA_COMMIT="ff8ee3ce96b7a7a27fb9db8a2c872840bb05a96e" # versão usada no rice
DEST="$HOME/.local/share/icons/Kora"

if [[ ! -d "$DEST" ]]; then
  TMP="$(mktemp -d)"
  trap 'rm -rf "$TMP"' EXIT

  mkdir -p "$TMP/kora"
  git -C "$TMP/kora" init -q
  git -C "$TMP/kora" remote add origin "$KORA_REPO"
  if git -C "$TMP/kora" fetch -q --depth 1 origin "$KORA_COMMIT"; then
    git -C "$TMP/kora" checkout -q FETCH_HEAD
  else
    echo "commit pinado indisponível; clonando a branch padrão..."
    rm -rf "$TMP/kora"
    git clone --depth 1 "$KORA_REPO" "$TMP/kora"
  fi

  mkdir -p "$HOME/.local/share/icons"
  cp -r "$TMP/kora/kora" "$DEST"
fi

gtk-update-icon-cache -f -t "$DEST" >/dev/null 2>&1 || true

kwriteconfig6 --file "$HOME/.config/kdeglobals" --group Icons --key Theme Kora
kwriteconfig6 --file "$HOME/.config/gtk-3.0/settings.ini" --group Settings --key gtk-icon-theme-name Kora
kwriteconfig6 --file "$HOME/.config/gtk-4.0/settings.ini" --group Settings --key gtk-icon-theme-name Kora

echo "Kora aplicado (KDE + GTK)."
if [[ "${1:-}" == "--restart" ]]; then
  systemctl --user restart plasma-plasmashell.service
  echo "Plasmashell reiniciado. Apps já abertos podem precisar ser reabertos."
else
  echo "Reinicie o plasmashell (ou faça logout/login) para atualizar os painéis."
fi
