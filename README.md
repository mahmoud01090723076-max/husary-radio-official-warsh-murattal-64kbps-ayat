# مصحف الحصري برواية ورش عن نافع — المرتل — من الإذاعة المصرية

مصحف كامل مرتَّل بصوت الشيخ **محمود خليل الحصري**، برواية **ورش عن نافع**، مأخوذ من
موقع إذاعة القرآن الكريم المصرية (`api.misrquran.gov.eg`)، مقطَّع إلى ملفات صوتية،
ملف لكل آية.

## الملفات

- العدد المتوقع عند الاكتمال: **6348 ملف**
  - 6236 ملف آية، كل ملف باسم `SSSAAA.mp3` (رقم السورة 3 خانات + رقم الآية 3 خانات).
  - 112 ملف بسملة، كل ملف باسم `SSS000.mp3`، يوضع في بداية كل سورة ما عدا الفاتحة
    (بسملتها هي الآية 1) والتوبة (لا بسملة لها).
- الترقيم والعدد (6236) على عدّ حفص، وهو العدّ الذي تبثّه الإذاعة، لا عدّ ورش (6214).

## الطريقة

1. تنزيل كل برنامج من الإذاعة (HLS ← mp3) ومقارنة مدة كل ملف بمدة قائمة التشغيل
   المنشورة، والفرق المقبول أقل من ثانيتين.
2. تفريغ صوتي بالكلمة (Whisper) مع تمرير نص الآيات المتوقعة كـ prompt، لأن التفريغ
   وحده يُسقط كلمات ويخطئ في الإملاء.
3. محاذاة عالمية (Needleman–Wunsch) بين كلمات التفريغ ونص المصحف، فلا يزحزح خطأ
   واحد كل الحدود التي بعده.
4. القص عند مركز السكوت بين الآيتين، لا عند أول كلمة ولا آخرها.
5. تحقق لكل ملف: أول كلمة فيه وأول كلمة في الآية، وآخر كلمة فيه وآخر كلمة في الآية،
   بمقارنة الهيكل الصامت للكلمة (إسقاط حروف المد وتوحيد التكرار) حتى لا تُعلَّم
   الكلمات السليمة بسبب اختلاف الإملاء.
6. حذف الاستعاذة من بداية كل برنامج، وحذف «صدق الله العظيم» من نهاية كل برنامج
   (تبقى في آخر ملف من سورة الناس 114:6).

لا يُطبَّق أي فلتر صوت (volume) على الملفات؛ الترميز من الماستر مباشرة بـ `libmp3lame`.

## الحالة

- عدد البرامج الكلي: 68 برنامجًا (تقسيم الإذاعة نفسها).
- البرامج المقطوعة: 4 من 68 (البرنامج 01: الفاتحة 1:1 ← البقرة 2:74، والبرنامج 02: البقرة 2:75 ← 2:138، والبرنامج 03: البقرة 2:139 ← 2:195، والبرنامج 04: البقرة 2:196 ← 2:245).
- البرامج المرفوعة: 4 من 68.
- السور المكتملة: 1 من 114 (الفاتحة، 7 آيات).
- التحقق رقمي: جدول حدود واحد لكل برنامج، `end(N) = start(N+1)` بلا فجوة ولا تراكب،
  مجموع مدد الملفات = مدى البرنامج بالظبط (2436.733 ثانية)، وكل ملف مطابق لطوله
  المخطط within 60ms. وللسور المكتملة: لصق الملفات ومقارنتها بماستر السورة
  (الفاتحة: 44.593 ثانية = 44.593 ثانية، إزاحة صفر، لا قفزات عند الحدود).
- أدوات البناء: `tools/build_boundaries.py` (يبني جدول الحدود لبرنامج واحد من ماستره
  وتفريغه: محاذاة عالمية + مراكز السكوت).
- التاريخ: 2026-12-08.

كل برنامج يُرفع في commit مستقل بعد اجتياز التحقق، ورسالة الـcommit تسمّي نطاقه،
مثل: `add: program 01 (Fatiha 1:1 - Baqarah 2:74)`.

---

# Al-Husary — Warsh 'an Nafi' — Murattal — Egyptian Quran Radio

Complete recitation of the Qur'an by Sheikh **Mahmoud Khalil Al-Husary** in the
**Warsh 'an Nafi'** narration, sourced from Egyptian Quran Radio
(`api.misrquran.gov.eg`) and cut into one audio file per ayah.

- Expected file count at completion: **6348** (6236 ayah files `SSSAAA.mp3`
  plus 112 basmala files `SSS000.mp3`; no basmala for surah 9, and the Fatiha's
  basmala is ayah 1:1 itself).
- Ayah numbering follows the Hafs count (6236) used by the radio, not Warsh's 6214.
- Method: HLS download with duration verification, prompt-guided word-level
  transcription, global alignment to the mushaf text, cuts placed at silence
  centres, and a first-word/last-word check on every file.
- No volume filter is applied; files are encoded from the master with libmp3lame.
- Build status: 68 programs total, 1 cut, 0 uploaded so far (program 01 is in
  final verification). Updated 2026-12-08.
