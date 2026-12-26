# حل صورة المحطة

الصورة سليمة، بس فيه بايتات مضافة بعد علامة نهاية PNG.

```bash
binwalk challenges/07-stego/station.png
# أو
python3 -c "d=open('challenges/07-stego/station.png','rb').read(); print(d.split(b'IEND',1)[1])"
```

النتيجة: `FLAG{4ft3r_th3_3nd}`

**الدرس:** الملف ممكن يبقى سليم ويشتغل، وفيه حاجة مركّبة على آخره. الحجم الزيادة هو الدليل.
