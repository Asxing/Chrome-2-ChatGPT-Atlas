#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 1 ]; then
  echo "Usage: $0 <CHROME_EXTENSION_ID>" >&2
  exit 1
fi

EXT_ID="$1"
SRC_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TEMPLATE="$SRC_DIR/com.openinatlas.host.json"

HOST_DIR="$HOME/Library/Application Support/AtlasOpener"
HOST_SH="$HOST_DIR/atlas_opener.sh"
HOST_PY="$HOST_DIR/atlas_opener.py"

DEST_DIR="$HOME/Library/Application Support/Google/Chrome/NativeMessagingHosts"
DEST="$DEST_DIR/com.openinatlas.host.json"

mkdir -p "$HOST_DIR" "$DEST_DIR"
/bin/cp "$SRC_DIR/atlas_opener.sh" "$HOST_SH"
/bin/cp "$SRC_DIR/atlas_opener.py" "$HOST_PY"
/bin/chmod +x "$HOST_SH" "$HOST_PY"

/bin/cp "$TEMPLATE" "$DEST"
/usr/bin/sed -i '' "s#__HOST_PATH__#${HOST_SH}#g" "$DEST"
/usr/bin/sed -i '' "s/__EXTENSION_ID__/${EXT_ID}/g" "$DEST"

echo "Installed native host manifest to: $DEST"
