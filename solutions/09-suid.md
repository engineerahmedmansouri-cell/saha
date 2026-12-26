# حل صلاحية زيادة

فيه ملف في `bin/` عليه بت SUID، وده اللي بيفرّقه عن إخواته.

```bash
find challenges/09-suid/bin -perm -4000 -type f
cat challenges/09-suid/bin/backup-helper
```

النتيجة: `FLAG{su1d_b1t_m4tt3rs}`

**الدرس:** أي ملف عليه SUID بيشتغل بصلاحيات مالكه. ده أسرع طريق تصعيد صلاحيات لو الملف فيه خطأ.
