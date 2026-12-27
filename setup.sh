#!/usr/bin/env bash
# Saha setup: installs the toolkit and builds the challenges.
# Runs automatically when the codespace is created (postCreateCommand).
set -e

echo "==> [1/3] apt update"
sudo apt-get update -qq

echo "==> [2/3] installing the tools"
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends \
  python3 python3-pip python3-venv \
  netcat-openbsd binwalk exiftool steghide john sqlmap sqlite3 jq curl \
  file git unzip zip xxd binutils gcc libc6-dev make vim less tree

if ! command -v ffuf >/dev/null 2>&1; then
  if ! sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq ffuf; then
    echo "    ffuf not in apt, downloading the release binary"
    FFUF_VER=2.1.0
    # sha256 taken from ffuf_2.1.0_checksums.txt published in the same release:
    # https://github.com/ffuf/ffuf/releases/download/v2.1.0/ffuf_2.1.0_checksums.txt
    # A download that does not match is not installed, ever.
    FFUF_SHA256=fc2c82736c14dcbea4daf3d3cf3878c1c4773008ba45c2bc0fceba7d17b40bb5
    curl -sSL "https://github.com/ffuf/ffuf/releases/download/v${FFUF_VER}/ffuf_${FFUF_VER}_linux_amd64.tar.gz" -o /tmp/ffuf.tgz
    if ! echo "${FFUF_SHA256}  /tmp/ffuf.tgz" | sha256sum -c - >/dev/null 2>&1; then
      echo "    checksum mismatch on ffuf_${FFUF_VER}_linux_amd64.tar.gz - refusing to install it"
      rm -f /tmp/ffuf.tgz
      exit 1
    fi
    sudo tar -xzf /tmp/ffuf.tgz -C /usr/local/bin ffuf
    sudo chmod +x /usr/local/bin/ffuf
  fi
fi

echo "==> [3/3] building the challenges"
python3 tools/build.py

echo
python3 tools/verify.py
echo
echo "Start at challenges/01-base64. Solutions are in solutions/ - try them yourself first."
