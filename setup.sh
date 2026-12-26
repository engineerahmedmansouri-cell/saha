#!/usr/bin/env bash
# CTF Lab setup: installs the toolkit and builds the beginner challenges.
# Runs automatically when the codespace is created (postCreateCommand).
set -e

echo "==> [1/4] apt update"
sudo apt-get update -qq

echo "==> [2/4] Installing CTF tools"
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends \
  python3 python3-pip python3-venv \
  netcat-openbsd binwalk exiftool steghide john sqlmap jq curl \
  file git unzip zip xxd binutils gcc libc6-dev make vim less tree

# ffuf: distro package first, official release binary as fallback
if ! command -v ffuf >/dev/null 2>&1; then
  if ! sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -qq ffuf; then
    echo "    ffuf not in apt, downloading release binary"
    FFUF_VER=2.1.0
    curl -sSL "https://github.com/ffuf/ffuf/releases/download/v${FFUF_VER}/ffuf_${FFUF_VER}_linux_amd64.tar.gz" -o /tmp/ffuf.tgz
    sudo tar -xzf /tmp/ffuf.tgz -C /usr/local/bin ffuf
    sudo chmod +x /usr/local/bin/ffuf
  fi
fi

echo "==> [3/4] Installing pwntools"
python3 -m pip install --user --break-system-packages --quiet --upgrade pwntools

echo "==> [4/4] Building practice challenges"
mkdir -p challenges
python3 - <<'PY'
import base64, pathlib
d = pathlib.Path("challenges")

# 1) base64
(d / "01_base64.txt").write_text(
    base64.b64encode(b"FLAG{b4s364_1s_4ll_y0u_n33d}\n").decode() + "\n")

# 2) ROT13
import codecs
(d / "02_rot13.txt").write_text(
    codecs.encode("FLAG{r0t13_3z4y_t00}\n", "rot13"))

# 3) hex
(d / "03_hex.txt").write_text(
    b"FLAG{h3x_1s_just_byt3s}\n".hex() + "\n")

# 4) flag hidden as a string inside a compiled binary
(d / "04_strings.c").write_text(r'''
#include <stdio.h>
static const char *hidden = "FLAG{str1ngs_s33s_3v3ryth1ng}";
int main(void) {
    printf("I only print this line. The flag is somewhere inside me.\n");
    (void)hidden;
    return 0;
}
''')
PY
gcc -O0 -o challenges/04_strings challenges/04_strings.c

cat > challenges/05_pwn.c <<'C'
#include <stdio.h>
#include <string.h>
int main(void) {
    char name[64];
    printf("Who taught you Linux? ");
    fflush(stdout);
    if (!fgets(name, sizeof(name), stdin)) return 1;
    name[strcspn(name, "\n")] = 0;
    if (strcmp(name, "Instinct") == 0) {
        printf("FLAG{pwn_sendline_w0rks}\n");
    } else {
        printf("Nope, try again.\n");
    }
    return 0;
}
C
gcc -O0 -o challenges/05_pwn challenges/05_pwn.c

echo "==> Done. Tools:"
for t in python3 nc binwalk exiftool steghide john sqlmap ffuf jq curl gcc; do
  printf '    %-10s %s\n' "$t" "$(command -v $t || echo MISSING)"
done
python3 -c "import pwn, sys; print('    pwntools   ', pwn.__version__ if hasattr(pwn,'__version__') else 'ok', '|', sys.version.split()[0])"
