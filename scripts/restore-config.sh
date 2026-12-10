#!/usr/bin/env bash
# Restaura um backup de config do KDE Plasma.
# Uso: ./scripts/restore-config.sh backups/kde-baseline-XXXX.tar.gz
set -euo pipefail

ARCHIVE="${1:?Uso: $0 <arquivo.tar.gz>}"
[ -f "$ARCHIVE" ] || { echo "Arquivo não encontrado: $ARCHIVE" >&2; exit 1; }

echo "Restaurando $ARCHIVE em $HOME ..."
tar -xzf "$ARCHIVE" -C "$HOME"

# Cache de tema/ícones do Plasma pode mascarar a restauração
rm -rf "$HOME/.cache/plasma"* "$HOME/.cache/icon-cache.kcache" 2>/dev/null || true

echo
echo "Pronto! Faça logout e login novamente para o Plasma recarregar tudo."
