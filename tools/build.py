#!/usr/bin/env python3
"""يبني تحديات ساحة من التعريفات اللي تحت.

بيشتغل في الكودسبيس أول ما يفتح (setup.sh بينادي عليه)، وينفع تشغّله في أي وقت:

    python3 tools/build.py

كل تحدي ليه مجلد في challenges/ فيه ملف README.md بالعربي والملفات اللي بيتحل بيها.
الحلول في solutions/ ومش بتتبني هنا.
"""

from __future__ import annotations

import base64
import codecs
import gzip
import hashlib
import os
import sqlite3
import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHALLENGES = ROOT / "challenges"


def write(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, bytes):
        path.write_bytes(data)
    else:
        path.write_text(data, encoding="utf-8")


def png(width: int, height: int, pixels: bytes) -> bytes:
    """صورة PNG صغيرة من غير أي مكتبة."""

    def chunk(kind: bytes, payload: bytes) -> bytes:
        return (
            struct.pack(">I", len(payload))
            + kind
            + payload
            + struct.pack(">I", zlib.crc32(kind + payload) & 0xFFFFFFFF)
        )

    header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    raw = b"".join(b"\x00" + pixels[row * width * 3:(row + 1) * width * 3] for row in range(height))
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", header)
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )


# --------------------------------------------------------------------------- 1
def build_base64(out: Path, spec: dict) -> str:
    write(out / "note.txt", base64.b64encode((spec["flag"] + "\n").encode()).decode() + "\n")
    return "الملف فيه نص مشفّر. فكّه وشوف."


# --------------------------------------------------------------------------- 2
def build_rot13(out: Path, spec: dict) -> str:
    write(out / "message.txt", codecs.encode(spec["flag"] + "\n", "rot13"))
    return "الرسالة متشفّرة بتبديل حروف بسيط. جرّب أشهر واحد في نوعه."


# --------------------------------------------------------------------------- 3
def build_hex(out: Path, spec: dict) -> str:
    write(out / "dump.txt", (spec["flag"] + "\n").encode().hex() + "\n")
    return "الأرقام دي مش أرقام، دي بايتات مكتوبة بنظام سِتّ عشري."


# --------------------------------------------------------------------------- 4
def build_strings(out: Path, spec: dict) -> str:
    source = f'''#include <stdio.h>

static const char *note = "{spec["flag"]}";
static const char *noise[] = {{
    "loading module", "checksum ok", "retrying connection", "buffer flushed",
    "session started", "session ended", "queue empty", "waiting for input"
}};

int main(void) {{
    for (unsigned i = 0; i < sizeof(noise) / sizeof(noise[0]); i++) {{
        printf("%s\\n", noise[i]);
    }}
    printf("nothing else to see here.\\n");
    (void)note;
    return 0;
}}
'''
    write(out / "program.c", source)
    import shutil
    import subprocess

    if shutil.which("gcc"):
        subprocess.run(
            ["gcc", "-O0", "-o", str(out / "program"), str(out / "program.c")],
            check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    return "البرنامج ده بيطبع كلام ملهوش لازمة. الإجابة جواه، مش في اللي بيطبعه."


# --------------------------------------------------------------------------- 5
def build_git(out: Path, spec: dict) -> str:
    import subprocess

    repo = out / "project"
    repo.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, GIT_AUTHOR_NAME="saha", GIT_AUTHOR_EMAIL="saha@example.com",
               GIT_COMMITTER_NAME="saha", GIT_COMMITTER_EMAIL="saha@example.com")

    def git(*args):
        subprocess.run(["git", "-C", str(repo), *args], check=True, env=env,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    git("init", "-q")
    write(repo / "notes.txt", "قائمة مهام المشروع.\n")
    git("add", "notes.txt")
    git("commit", "-q", "-m", "add the notes file")

    write(repo / "config.ini", f"[backup]\ntoken = {spec['flag']}\n")
    git("add", "config.ini")
    git("commit", "-q", "-m", "add backup settings")

    write(repo / "config.ini", "[backup]\ntoken = removed\n")
    git("add", "config.ini")
    git("commit", "-q", "-m", "remove the token before publishing")

    return "المطوّر شال التوكن من الملف قبل ما ينشر. التاريخ بيحتفظ باللي اتشال."


# --------------------------------------------------------------------------- 6
def build_log(out: Path, spec: dict) -> str:
    lines = []
    for i in range(180):
        lines.append(
            f'10.0.0.{i % 12 + 2} - - [26/Dec/2026:0{i % 9}:{i % 60:02d}:11 +0000] '
            f'"GET /assets/app.css HTTP/1.1" 200 {1200 + i} "-" "Mozilla/5.0"'
        )
    lines.insert(
        97,
        '203.0.113.77 - - [26/Dec/2026:03:41:07 +0000] '
        '"GET /backup/config.php.bak HTTP/1.1" 200 4211 "-" '
        f'"sqlmap/1.8#stable (https://sqlmap.org)" "{spec["flag"]}"',
    )
    write(out / "access.log", "\n".join(lines) + "\n")
    return "لوج سيرفر فيه زائر واحد مش زائر عادي. الأداة اللي استخدمها بتقول هويته."


# --------------------------------------------------------------------------- 7
def build_stego(out: Path, spec: dict) -> str:
    width, height = 64, 64
    pixels = bytearray()
    for y in range(height):
        for x in range(width):
            pixels += bytes(((x * 4) % 256, (y * 4) % 256, ((x + y) * 2) % 256))
    image = png(width, height, bytes(pixels))
    write(out / "station.png", image + spec["flag"].encode() + b"\n")
    return "الصورة سليمة، بس آخرها فيه حاجة مش من الصورة."


# --------------------------------------------------------------------------- 8
def build_hash(out: Path, spec: dict) -> str:
    word = spec["meta"]["word"]
    digest = hashlib.md5(word.encode()).hexdigest()
    words = [f"word{i:04d}" for i in range(1, 4000)]
    words.insert(2500, word)
    write(out / "hash.txt", digest + "\n")
    write(out / "words.txt", "\n".join(words) + "\n")
    return "هاش MD5 لكلمة من قائمة الكلمات اللي معاك."


# --------------------------------------------------------------------------- 9
def build_suid(out: Path, spec: dict) -> str:
    write(out / "bin/backup-helper", f"#!/bin/sh\n# {spec['flag']}\necho backup complete\n")
    os.chmod(out / "bin/backup-helper", 0o4755)
    write(out / "bin/readme.txt", "أدوات الصيانة في المجلد ده.\n")
    write(out / "bin/cleanup.sh", "#!/bin/sh\necho cleaned\n")
    os.chmod(out / "bin/cleanup.sh", 0o755)
    return "فيه ملف في المجلد ده ليه صلاحية زيادة عن اللازم. لاقيه."


# --------------------------------------------------------------------------- 10
def build_cron(out: Path, spec: dict) -> str:
    write(out / "etc/crontab", "*/5 * * * * root /opt/tasks/rotate.sh\n")
    write(out / "opt/tasks/rotate.sh", "#!/bin/sh\n# نسخة قديمة من السكربت، مش مستخدمة\n"
                                       f"# {spec['flag']}\necho rotating logs\n")
    os.chmod(out / "opt/tasks/rotate.sh", 0o777)
    write(out / "opt/tasks/README.txt", "مهام مجدولة. السكربت بيتشغّل كل 5 دقايق.\n")
    return "سكربت بيتشغّل تلقائياً، وأي حد يقدر يعدّله. بص جوه المجلد."


# --------------------------------------------------------------------------- 11
def build_sqli(out: Path, spec: dict) -> str:
    database = out / "shop.db"
    if database.exists():
        database.unlink()
    connection = sqlite3.connect(database)
    connection.execute("CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT, price REAL)")
    connection.execute("CREATE TABLE private_notes (id INTEGER PRIMARY KEY, note TEXT)")
    connection.executemany(
        "INSERT INTO products (name, price) VALUES (?, ?)",
        [("lamp", 120.0), ("desk", 640.0), ("chair", 890.0)],
    )
    connection.execute("INSERT INTO private_notes (note) VALUES (?)", (spec["flag"],))
    connection.commit()
    connection.close()
    write(out / "query.sql", "-- الاستعلام اللي الصفحة بتنفّذه\nSELECT name, price FROM products WHERE id = 1;\n")
    write(out / "schema.txt", "products(id, name, price)\nprivate_notes(id, note)\n")
    return "قاعدة بيانات فيها جدول مش المفروض تشوفه. استعلام UNION بسيط بيوصلك."


# --------------------------------------------------------------------------- 12
def build_chain(out: Path, spec: dict) -> str:
    layer = (spec["flag"] + "\n").encode()
    layer = codecs.encode(layer.decode(), "rot13").encode()
    layer = gzip.compress(layer)
    layer = base64.b64encode(layer)
    layer = layer.hex().encode()
    write(out / "payload.bin", layer)
    return "أربع طبقات: سِتّ عشري، وبعده base64، وبعده gzip، وبعده تبديل حروف."


BUILDERS = {
    "base64": build_base64,
    "rot13": build_rot13,
    "hex": build_hex,
    "strings": build_strings,
    "git": build_git,
    "log": build_log,
    "stego": build_stego,
    "hash": build_hash,
    "suid": build_suid,
    "cron": build_cron,
    "sqli": build_sqli,
    "chain": build_chain,
}

SPECS = [
    {"id": 1, "slug": "base64", "builder": "base64", "level": 1, "category": "ترميز",
     "title": "خطاب مشفّر", "flag": "FLAG{b4s364_1s_4ll_y0u_n33d}",
     "hint": "فيه أمر في اللينكس اسمه زي اسم الترميز نفسه."},
    {"id": 2, "slug": "rot13", "builder": "rot13", "level": 1, "category": "ترميز",
     "title": "رسالة مقلوبة", "flag": "FLAG{r0t13_3z4y_t00}",
     "hint": "الحروف رجعت 13 خطوة. رجّعها 13 تاني."},
    {"id": 3, "slug": "hex", "builder": "hex", "level": 1, "category": "ترميز",
     "title": "أرقام سِتّ عشرية", "flag": "FLAG{h3x_1s_just_byt3s}",
     "hint": "كل بايت مكتوب بحرفين. حوّلها لملف وقريها."},
    {"id": 4, "slug": "strings", "builder": "strings", "level": 1, "category": "برامج",
     "title": "جوه البرنامج", "flag": "FLAG{str1ngs_s33s_3v3ryth1ng}",
     "hint": "البرنامج بيتكلم كتير، والإجابة في اللي مش بيتطبع."},
    {"id": 5, "slug": "git", "builder": "git", "level": 2, "category": "تاريخ",
     "title": "التوكن اللي اتشال", "flag": "FLAG{th3_h1st0ry_r3m3mb3rs}",
     "hint": "الملف الحالي نضيف. الماضي هو اللي فيه الكلام."},
    {"id": 6, "slug": "log", "builder": "log", "level": 2, "category": "تحليل لوجات",
     "title": "زائر مش عادي", "flag": "FLAG{l0gs_t3ll_th3_truth}",
     "hint": "بص على الـ user-agent في الطلبات."},
    {"id": 7, "slug": "stego", "builder": "stego", "level": 2, "category": "ستيجو",
     "title": "صورة المحطة", "flag": "FLAG{4ft3r_th3_3nd}",
     "hint": "الصورة بتنتهي عند علامة معروفة، والكلام بعديها."},
    {"id": 8, "slug": "hash", "builder": "hash", "level": 2, "category": "كسر هاشات",
     "title": "كلمة من قائمة", "flag": "FLAG{harbor}",
     "meta": {"word": "harbor"},
     "hint": "مش محتاج قوة جهاز، محتاج تجرّب القائمة اللي معاك."},
    {"id": 9, "slug": "suid", "builder": "suid", "level": 3, "category": "لينكس",
     "title": "صلاحية زيادة", "flag": "FLAG{su1d_b1t_m4tt3rs}",
     "hint": "دور على ملف صلاحياته مختلفة عن إخواته."},
    {"id": 10, "slug": "cron", "builder": "cron", "level": 3, "category": "لينكس",
     "title": "سكربت كل خمس دقايق", "flag": "FLAG{cr0n_wr1t4bl3_1s_b4d}",
     "hint": "ملف بيتنفّذ تلقائياً ومفتوح للكتابة يعني مين يقدر يعمل إيه؟"},
    {"id": 11, "slug": "sqli", "builder": "sqli", "level": 3, "category": "ويب",
     "title": "جدول مش ظاهر", "flag": "FLAG{un10n_s3l3cts_3v3ryth1ng}",
     "hint": "الاستعلام بيختار عمودين. خلي الاتنين يطلعوا حاجة تانية."},
    {"id": 12, "slug": "chain", "builder": "chain", "level": 3, "category": "ترميز",
     "title": "أربع طبقات", "flag": "FLAG{l4y3r_by_l4y3r}",
     "hint": "افكّ طبقة طبقة، وكل مرة شوف الناتج شكله إيه."},
]


def main() -> int:
    CHALLENGES.mkdir(parents=True, exist_ok=True)
    for spec in SPECS:
        out = CHALLENGES / f"{spec['id']:02d}-{spec['slug']}"
        if out.exists():
            for item in sorted(out.rglob("*"), reverse=True):
                if item.is_file():
                    item.unlink()
                elif item.is_dir():
                    item.rmdir()
        out.mkdir(parents=True, exist_ok=True)
        note = BUILDERS[spec["builder"]](out, spec)
        write(
            out / "README.md",
            f"# {spec['id']:02d} — {spec['title']}\n\n"
            f"**المستوى:** {'مبتدئ' if spec['level'] == 1 else 'متوسط' if spec['level'] == 2 else 'متقدم'} · "
            f"**المجال:** {spec['category']}\n\n"
            f"{note}\n\n"
            f"**تلميح:** {spec['hint']}\n\n"
            f"الحل في `solutions/{spec['id']:02d}-{spec['slug']}.md`.\n",
        )
        print(f"  {spec['id']:02d} {spec['slug']:<8} ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
