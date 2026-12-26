# حل كلمة من قائمة

الهاش MD5، والقائمة فيها 4000 كلمة واحدة منهم هي الأصل.

```bash
python3 - <<'PY'
import hashlib
target = open('challenges/08-hash/hash.txt').read().strip()
for word in open('challenges/08-hash/words.txt').read().split():
    if hashlib.md5(word.encode()).hexdigest() == target:
        print('FLAG{' + word + '}')
PY
```

النتيجة: `FLAG{harbor}`

**الدرس:** كلمة السر القصيرة من القاموس بتتكسر في ثانية. الطول لوحده مش حماية، لازم عشوائية.
