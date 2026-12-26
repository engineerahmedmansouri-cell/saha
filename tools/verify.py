#!/usr/bin/env python3
"""يحل التحديات الاثناشر ويتأكد إن كل واحد فيهم بيتحل فعلاً.

ده اختبار المشروع على نفسه: لو التحدي اتبنى غلط أو الإجابة مش موجودة،
السكربت ده بيفشل. شغّله بعد build.py:

    python3 tools/verify.py
"""

from __future__ import annotations

import base64
import codecs
import gzip
import hashlib
import sqlite3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CH = ROOT / "challenges"

sys.path.insert(0, str(ROOT / "tools"))
from build import SPECS  # noqa: E402

failures = []


def check(spec, ok, detail=""):
    label = f"{spec['id']:02d} {spec['slug']}"
    if ok:
        print(f"  ok    {label}")
    else:
        print(f"  FAIL  {label} {detail}")
        failures.append(label)


def find(spec):
    return CH / f"{spec['id']:02d}-{spec['slug']}"


def solve_base64(spec):
    text = (find(spec) / "note.txt").read_text().strip()
    return base64.b64decode(text).decode()


def solve_rot13(spec):
    return codecs.decode((find(spec) / "message.txt").read_text(), "rot13")


def solve_hex(spec):
    return bytes.fromhex((find(spec) / "dump.txt").read_text().strip()).decode()


def solve_strings(spec):
    binary = find(spec) / "program"
    output = subprocess.run(["strings", str(binary)], capture_output=True, text=True).stdout
    return output


def solve_git(spec):
    repo = find(spec) / "project"
    return subprocess.run(
        ["git", "-C", str(repo), "log", "-p"], capture_output=True, text=True
    ).stdout


def solve_log(spec):
    return (find(spec) / "access.log").read_text()


def solve_stego(spec):
    data = (find(spec) / "station.png").read_bytes()
    return data.split(b"IEND", 1)[1].decode(errors="replace")


def solve_hash(spec):
    digest = (find(spec) / "hash.txt").read_text().strip()
    for word in (find(spec) / "words.txt").read_text().split():
        if hashlib.md5(word.encode()).hexdigest() == digest:
            return "FLAG{" + word + "}"
    return ""


def solve_suid(spec):
    for path in (find(spec) / "bin").iterdir():
        if path.is_file() and path.stat().st_mode & 0o4000:
            return path.read_text()
    return ""


def solve_cron(spec):
    return (find(spec) / "opt/tasks/rotate.sh").read_text()


def solve_sqli(spec):
    connection = sqlite3.connect(find(spec) / "shop.db")
    rows = connection.execute(
        "SELECT name, price FROM products WHERE id = -1 UNION SELECT note, 0 FROM private_notes"
    ).fetchall()
    connection.close()
    return " ".join(str(row[0]) for row in rows)


def solve_chain(spec):
    data = (find(spec) / "payload.bin").read_text().strip()
    layer = bytes.fromhex(data)
    layer = base64.b64decode(layer)
    layer = gzip.decompress(layer)
    return codecs.decode(layer.decode(), "rot13")


SOLVERS = {
    "base64": solve_base64,
    "rot13": solve_rot13,
    "hex": solve_hex,
    "strings": solve_strings,
    "git": solve_git,
    "log": solve_log,
    "stego": solve_stego,
    "hash": solve_hash,
    "suid": solve_suid,
    "cron": solve_cron,
    "sqli": solve_sqli,
    "chain": solve_chain,
}


def main() -> int:
    if not CH.exists():
        print("challenges/ is missing. Run python3 tools/build.py first.")
        return 2

    print("solving the twelve challenges:")
    for spec in SPECS:
        solver = SOLVERS[spec["builder"]]
        try:
            answer = solver(spec)
        except Exception as error:  # noqa: BLE001
            check(spec, False, f"({type(error).__name__}: {error})")
            continue
        check(spec, spec["flag"] in answer, f"— مش لاقي {spec['flag']}")

    print()
    if failures:
        print(f"failed: {len(failures)} of {len(SPECS)}")
        return 1
    print(f"all twelve solved: {len(SPECS)}/{len(SPECS)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
