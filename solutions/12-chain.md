# حل أربع طبقات

أربع طبقات متتالية: سِتّ عشري، ثم base64، ثم gzip، ثم ROT13.

```bash
python3 - <<'PY'
import base64, codecs, gzip
data = bytes.fromhex(open('challenges/12-chain/payload.bin').read().strip())
data = base64.b64decode(data)
data = gzip.decompress(data)
print(codecs.decode(data.decode(), 'rot13'))
PY
```

النتيجة: `FLAG{l4y3r_by_l4y3r}`

**الدرس:** الترميز المتعدد مش حماية، هو وقت زيادة. حل طبقة طبقة واقرا الناتج كل مرة بدل ما تحاول تفكّهم مع بعض.
