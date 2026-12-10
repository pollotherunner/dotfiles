#!/usr/bin/env bash
# Deixa o KRunner em modo free-floating (janela flutuante centralizada).
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cp "$REPO_ROOT/krunner/krunnerrc" "$HOME/.config/krunnerrc"

echo "KRunner free-floating aplicado. Se ele estiver aberto, feche e abra de novo."
