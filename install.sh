#!/usr/bin/env bash
echo "[pre-env] Preparing to execute p2l"
mkdir -p ~/.local/share/org.chlorid.tools.p2l/tmp-installer/
wget -O ~/.local/share/org.chlorid.tools.p2l/tmp-installer/p2l https://github.com/chlorid-tools/p2l/releases/latest/download/p2l-linux-x86_64
chmod +x ~/.local/share/org.chlorid.tools.p2l/tmp-installer/p2l
echo "[pre-env] Executing p2l"
~/.local/share/org.chlorid.tools.p2l/tmp-installer/p2l