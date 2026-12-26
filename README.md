# CTF Lab — مختبر CTF

بيئة لينكس جاهزة (Ubuntu 24.04) على GitHub Codespaces، بتفتح من متصفح الموبايل، مجانية ومن غير كارت بنك.

A ready-to-use Linux lab for CTF beginners, running free on GitHub Codespaces.

## افتح البيئة / Open

https://codespaces.new/engineerahmedmansouri-cell/ctf-lab

أو من صفحة الريبو: **Code → Codespaces → Create codespace on main**.

الشرح الكامل بالعربي في [ابدأ من هنا.md](ابدأ%20من%20هنا.md).

## الأدوات المثبتة / Installed tools

| الأداة | الاستخدام |
| --- | --- |
| python3 + pwntools | سكربتات وبفّر أوفر فلو |
| nc (netcat) | الاتصال بخدمات CTF |
| binwalk | الملفات المخبّى جواها ملفات تانية |
| exiftool | بيانات الصور والملفات |
| steghide | إخفاء/استخراج بيانات جوه الصور |
| john | كسر الهاشات |
| sqlmap | حقن SQL |
| ffuf | فحص المسارات والبارامترات |
| jq | تنسيق JSON |
| curl | طلبات HTTP |
| gcc, gdb, binutils | بناء وتحليل البرامج |

## الملفات

- `.devcontainer.json` — إعداد البيئة (بيتبني أول مرة الكودسبيس بتفتح).
- `setup.sh` — سكربت تثبيت الأدوات وبناء التحديات.
- `challenges/` — ٥ تحديات مبتدئين.
- `ابدأ من هنا.md` — خطوات الفتح من الموبايل وحل أول ٥ تحديات.

## الحصة المجانية / Free quota

حساب GitHub الشخصي المجاني فيه ١٢٠ ساعة-نواة شهريًا (حوالي ٦٠ ساعة على جهاز 2-core) + ١٥ جيجا تخزين. مفيش كارت مطلوب؛ لو خلصت الحصة الاستخدام بيتقفل لحد أول الشهر الجديد.

Free personal accounts include 120 core-hours and 15 GB-month of Codespaces storage, no payment method required.

## الترخيص

للاستخدام الشخصي.
