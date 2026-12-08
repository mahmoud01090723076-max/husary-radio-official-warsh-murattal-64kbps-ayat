# قائمة "مشكوك فيهم" — حصة ٧٧–١١٤

كل سطر: الملف، القياس، سبب الشك. الحالة: محدش اتصرف عليه إلا لو مكتوب "اتصلح".

## فحص الكلمة المقطوعة (١٣٠ ملف ذيله صوت، مش سكوت)
- 089007 — 3 كلمات متوقعة، التفريغ النضيف سمع 2: «ارماذات العماد». السبب دمج «ذات» في «ارم». المدة 2.9 ث/كلمة طبيعية.
- 089017 — 5 متوقعة، 4 مسموعة: «كلا بلا تكرمون اليتين». دمج «بل لا».
- 090012 — 4 متوقعة، 3 مسموعة: «وما ادرك ملعقب». دمج «ما أدراك».
- 095002 — 2 متوقعة، 1 مسموعة: «وطوريسينين». دمج «طور سينين».
- 101002 — 2 متوقعة، 1 مسموعة: «مالقارعه». دمج «ما القارعة».
- 104005 — 4 متوقعة، 3 مسموعة: «وما ادرك ملحطم». دمج «ما أدراك».

## من البوابة (فشلوا البوابة والرأي التاني ما حسمهمش)
- 077011 — «وإذا الرسل أقتت»: البوابة 0.57/0.57، النضيف سمع «واذا وسل اقط». المدة 5.0 ث لـ3 كلمات، بين سكوتين في الماستر (1466.73–1467.99 و1471.71–1473.00). حكمي: سليم، whisper مش سامع «أقتت».
- 089023 — «وجيء يومئذ بجهنم...»: البوابة 0.33/0.67، النضيف سمع النص التاني للآية بس (9 كلمات، 22.15 ث = 2.46 ث/كلمة). المدى والكثافة طبيعيين بس الجزء الأول ما اتسمعش.
- 093001 — «والضحى» (كلمة واحدة، 2.04 ث): النضيف سمع «وضوحه».

## اتصلح واترفع
- 077050/078000 (الحد كان جوّه «يؤمنون») · 086000 (بسملة قديمة 8.15 ث) · 080042 (نسخة قديمة على المستودع) · 088014/088015/088016/088017 (حدود الغاشية) · 099000–099006 و104000–104004 (الزلزلة والتكاثر، حدود صفرية) · 112000 (قطع «الرحيم») · 100003/100004 (الحد جوّه «فأثرن»).

## Boundary suspects found by the "cut inside a word AND loud" sweep (Dec 8, after 08:50)
Method: every cut point in 77-114 (1564 points) tested against the master transcript word
spans with the correct s/e/w keys, then the master RMS envelope (16k mono, 10 ms frames)
read at the cut. A true defect shows a near-silent dip a few hundred ms before a cut that
lands on loud audio. Measured values below; not yet fixed, needs a listen before recutting.

- 091005/091006  cut 722.48  RMS@cut 2451  nearest dip 722.01 (RMS 9)   -> 0.47 s late
- 093000/093001  cut 978.35  RMS@cut  855  nearest dip 977.89 (RMS 10)  -> 0.46 s late (basmalah file)
- 093003/093004  cut 993.54  RMS@cut 3072  nearest dip 993.36 (RMS 622) -> dip not silent, probably wasl, leave
- 095002/095003  cut 1140.08 RMS@cut 2985  nearest dip 1139.65 (RMS 11) -> 0.43 s late
- 096009/096010  cut 1275.28 RMS@cut 1757  nearest dip 1274.78 (RMS 9)  -> 0.50 s late
- 077045/077046  cut 1788.83 RMS@cut  347  no silent dip nearby        -> probably fine
- 089022/089023  cut 420.22  RMS@cut  465  dip minimum itself          -> FIXED and pushed (89 = b3d8a09 / 206e7e8)

## sec/word sweep vs program mean (final review, Dec 8)

Criterion: file sec/word more than 40% away from its program mean (11041946 = 2.506, 11041978 = 2.166, 11041983 = 2.138).
47 of 652 files fall outside, but almost all are 2-3 word ayahs where sec/word is naturally high;
the bucket-median comparison is the meaningful test (7 flags, listed above).
The 10 files that are too SHORT for their word count are the risky direction (possible truncation).
Measured start/end against the master silence dips:

- 077031  dur 8.46 s  spw 1.41  (6 words, -44%)
- 079006  dur 3.60 s  spw 1.20  (3 words, -44%)
- 088020  dur 4.68 s  spw 1.17  (4 words, -45%)
- 089005  dur 7.47 s  spw 1.25  (6 words, -42%)
- 092002  dur 3.51 s  spw 1.17  (3 words, -45%)
- 094006  dur 4.90 s  spw 1.22  (4 words, -43%)
- 097005  dur 4.74 s  spw 0.95  (5 words, -56%)
- 100004  dur 2.96 s  spw 0.99  (3 words, -54%)
- 112000  dur 4.64 s  spw 1.16  (4 words, -46%)
- 113002  dur 5.12 s  spw 1.28  (4 words, -40%)

Six of these have a loud edge, i.e. the boundary does not sit on a silence (RMS read from the master at the cut):

- 079006  start 33.39 sits 0.34 s after a dip (RMS 14); head RMS 1045
- 092002  start 823.42 and end 826.94 both in sound (nearest dips RMS 927 / 286); head 1005 tail 989
- 097005  start 1408.53 has no silence nearby (nearest dip RMS 651); head 1346
- 100004  end 1703.51 in sound (nearest dip 0.38 s later, RMS 40); tail 3368
- 112000  end 2436.60 in sound (dip at 2436.80, RMS 7); tail 2110 - basmalah running into 112:1
- 113002  end 2475.05 in sound (dip at 2475.38, RMS 15); tail 2414

Not fixed: each needs a listen to tell a wasl join (no pause between ayahs, cut can only land in sound)
from a real truncation. Same handling as the four suspects in the section above.
