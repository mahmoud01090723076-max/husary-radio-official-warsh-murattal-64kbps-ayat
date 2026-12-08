# Uncertain list - agent share surahs 22-26

One line per item: file | ayah | measurement | what is unresolved.
Nothing here is a confirmed defect; confirmed defects are fixed before upload.

## Surah 22 - clear
All 79 files pass the gate. Three were doubtful during cutting and were cleared by cross-correlation
against the master at lag +0.000: 022005 0.9748, 022041 0.9834, 022049 0.9806. Nothing outstanding.

## Surah 23 - clear
All 119 files pass the gate (word gate, duration = table span, zero gap/overlap; sum 2202.217 s vs plan 2202.215 s).
Three real boundary defects were found by the gate and fixed through overrides in program 11042007:
  023050 | 23:50 | start 1311.875 -> 1295.710 (quiet point, energy 0.008) | fixed, neighbour 023049 re-cut
  023074 | 23:74 | start 1755.05 -> 1738.840 (energy 0.008) | file was 1.25 s for 8 words | fixed, neighbour 023073 re-cut
  023083 | 23:83 | end 1910.325 -> 1921.715 (energy 0.010) | file cut before the last three words | fixed, neighbour 023084 re-cut
One false positive: 023033 - the prompted gate read truncated the tail, a clean read (beam5, no prompt)
heard the whole ayah (head 1.0, tail 0.71). No change made. Nothing outstanding.

## Surah 24 - clear
All 65 files pass the gate (word gate, duration = table span, zero gap/overlap; sum 2752.107 s vs plan 2752.105 s).
One real boundary defect found and fixed through an override in program 11042003:
  024050 | 24:50 | end 2079.225 -> 2086.235 (quiet point, energy 0.007) | the file cut before "بل أولئك هم الظالمون"
        | the words sit at 2076.78-2082.3; neighbour 024051 re-cut as well | fixed
Three false positives cleared by a clean second-opinion read (beam5, no prompt): 024030 (tail 1.0),
024031 (head 0.89 / tail 0.95), 024043 (head 0.89 / tail 0.73). No change made. Nothing outstanding.

## Surah 25 - clear (one file accepted on evidence)
All 78 files pass the gate except 025044, accepted on direct evidence (see below). Sum 1795.837 s vs plan 1795.835 s.
Two real boundary defects fixed through overrides:
  025070 | 25:70 | start 154.600 -> 128.590, end 162.460 -> 161.145 | the ayah is 16 words in 7.86 s;
        | read: 25:69 ends 127.3, 25:70 starts "إلا" 129.1, ends "رحيما" 160.6, 25:71 starts 161.74
        | neighbours 025069 and 025071 re-cut | fixed, all three pass
  025044 | 25:44 | end 1875.245 -> 1873.280 | the old end ran 2 s into 25:45 (its first word "ألم" starts 1874.2)
        | neighbour 025045 re-cut | fixed
025044 | 25:44 | gate tail 0.45 | NOT a defect. Whisper drops the last five words every time it reads the whole file
  (the program transcript shows the same, coverage 0.53). A directed read of 1858-1876 hears them with times:
  "إن هم إلا كالأنعام" 1858.0-1864.3, "بل هم أضل سبيلا" 1865.5-1871.2, all inside the file span 1842.740-1873.280.
  The owner reviewed this evidence and ruled the file stands.

## سورة 26 (الشعراء) — 228 ملف (بسملة + 227 آية)
البرنامجان: 11041984 (26:1-26:159) و11041962 (26:160-227).
البوابة: 222 من 228. الستة المرفوضون اتفحصوا بالكلام الحقيقي وطلعوا سليمين:
- 026001 (طسم): الحروف كاملة 293.0-301.4 داخل مدى 292.5-302.24، سكوت حقيقي قبلها (RMS 59 عند 292) وبعدها (301.4-302.2).
- 026004: الآية كاملة، whisper سمع «إن شأن» بدل «إن نشأ».
- 026049: 21 كلمة كاملة لآخر «ولأصلبنكم أجمعين» (في رواية ورش «فلسوف تعلمون لأقطعن... أجمعين» آية واحدة).
- 026060: «فأتبعوهم مشرقين» كاملة، 4.56 ث سكوت في أول الملف.
- 026197: whisper عمل loop «ايه» 12 مرة؛ القراءة النضيفة 7 كلمات مرة واحدة، مفيش تكرار.
- 026227 (آخر آية): كاملة لآخر «ينقلبون»، والملف بينتهي عند 786.415 = بداية بسملة سورة 27 (مفيش بسملة ولا «صدق الله العظيم» جوّه الملف).
overrides: 11041984 idx 19,22,30,58,59,80,81,88,89 — 11041962 idx 5,6.
نقاط القص: 634 نقطة، جوّه كلمة 5، بدون هبوط طاقة 0. فحص السكوت الصامت: 634 نقطة، صفر إشارة.
المدد مطابقة للجدول: 160 صف = 2080.775 ث، 68 صف = 773.700 ث، الفرق الكلي +0.004 ث.
الرفع: 128k a774e2a — 64k 5ae2af6.

## قاعدة التكرار — أُلغيت قبل التنفيذ (09:44)
فحصت التكرار في 492 ملف بالـn-gram (3-5 كلمات) مقابل نص الآية، وقرأت 32 ملف كان تفريغهم ناقصاً.
مرشحون اتأكدوا بالقراءة: 023024 (إعادة «إن يتفضل عليكم» بعد سكوت 9.3 ث)، 023033 (إعادة «بشر مثلكم يأكل مما تأكلون» بعد سكوت 7 ث)، 024039 (إعادة «حتى إذا جاءه لم» بعد سكوت 10.5 ث).
ما اتقصّش ولا ملف منهم ولا أي ملف تاني: الشغل كله كان قراءة وتفريغ فقط.
قرار المستخدم: إعادة الشيخ جزء من تلاوته ومش بنشيلها. مفيش أي ملف اتعدّل أو اترفع تاني بسبب التكرار.
التحقق: md5 للملفات الخمسة (023024، 023033، 024039، 024061، 025003) في 128 و64 مطابق لنسخ المستودعين، وتواريخ تعديلها من وقت القص الأصلي (06:58-08:14).
ملاحظة جانبية: 024055 تفريغها الأول كان بيقسّم الحروف فطلع 70 كلمة؛ القراءة التانية بتوقيتات بتوري الآية مرة واحدة.

## سورة 51 (الآيات 38-60) — 23 ملف
الماستر 11041989 (الذاريات 38 حتى القمر 55). تفريغ نضيف بدون VAD 21/21 شريحة، جدول محاذاة عالمي واحد، صفوفي 51:38-60.
override واحد: idx 12 = 165.050 — بداية 51:50. الجدول كان بيبدأها عند 172.3 فكانت «ففروا إلى الله» (165.14-170.58) بتقع في 051049 ويبقى 051050 ناقص أول ثلاث كلمات. السكوت الحقيقي عند 165.05 (طاقة 86 مقابل 1900).
البوابة: 23/23 بعد التصحيح. المدد مطابقة للجدول في النسختين. الرفع: 128k 7089bf3 — 64k 7c988f6.

## سورة 46 (الآيات 1-25) — 25 ملف (046000 و046026-046035 كانوا موجودين)
الماستر 11041933 (الدخان 30 حتى الأحقاف 25). تفريغ نضيف بدون VAD 19/19 شريحة، جدول عالمي واحد، صفوفي 46:0-25.
overrides: idx 71 = 1329.550 (بداية 46:3 — الجدول كان بيدي 46:2 مدى 41.88 ث لـ6 كلمات و46:3 مدى 2.96 ث لـ15 كلمة)، idx 72 = 1360.580 (بداية 46:4). بعد التصحيح 46:2 = 9.85 ث/6، 46:3 = 31.03 ث/15، 46:4 = 49.4 ث/29.
الوصلات: 046000 ذيل 17.2 / 046001 رأس 20.0 — 046025 ذيل 21.8 / 046026 رأس 15.6 (سكوت لسكوت في الحالتين).
البوابة: 25/25. المدد مطابقة. الرفع: 128k 17fa037 — 64k 2b10690. سورة 46 بقت 36 ملف كاملة في المستودعين.

## سورة 36 (يس) — 84 ملف (بسملة + 83 آية)
برنامجان: 11041957 (فاطر 5 حتى يس 54) لـ36:0-54، و11041988 (يس 55 حتى الصافات 182) لـ36:55-83. تفريغ نضيف بدون VAD (20/20 و21/21 شريحة)، جدول محاذاة عالمي واحد لكل برنامج.
«يس» (36:1): الحرفان كاملان (يا/سين) من 1304.0 إلى 1309.3، سكوت حقيقي قبلهما (RMS 11 عند 1303.81) وبعدهما (RMS 10 عند 1309.26).
overrides: 11041957 idx 60 = 1612.380 (بداية 36:19؛ الجدول كان بيحط ذيل 36:18 «منا عذاب أليم» 1605.8-1611 جوّه 36:19)، idx 61 = 1635.000 (بداية 36:20). 11041988 idx 5 = 63.050 (بداية 36:60؛ الجدول كان بيدي 36:59 20.4 ث/4 كلمات و36:60 8.3 ث/13 كلمة).
الوصل 36:54|36:55: رأس 11041988 استعاذة 0-4.1 وبسملة 6.0-9.5 ثم 36:55؛ 036055 يبدأ 12.2 داخل سكوت حقيقي (RMS 19-27)، و036054 ينتهي على سكوت.
آخر آية 36:83 تنتهي 453.83 قبل 37:1؛ لا «صدق الله العظيم» داخل الملف.
البوابة: 84/84. المدد مطابقة للجدول في النسختين (55 صف + 29 صف). الرفع: 128k d65451b — 64k c148370.
