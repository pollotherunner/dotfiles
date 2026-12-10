#!/usr/bin/env bash
# Atalhos do rice:
#   Super (Meta) -> KRunner (mesmo motor de busca do menu iniciar do KDE)
#   Alt+F1       -> Application Launcher antigo (sem widget no painel)
set -euo pipefail

# Libera o Meta do launcher (mantém Alt+F1)
busctl --user call org.kde.kglobalaccel /kglobalaccel org.kde.KGlobalAccel \
  setForeignShortcut asai 4 \
  plasmashell "activate application launcher" plasmashell "Activate Application Launcher" \
  1 150994992

# Super (Meta) -> KRunner
busctl --user call org.kde.kglobalaccel /kglobalaccel org.kde.KGlobalAccel \
  setForeignShortcut asai 4 \
  org.kde.krunner.desktop _launch KRunner KRunner \
  1 16777250

echo "Atalhos aplicados: Super -> KRunner, Alt+F1 -> launcher."
