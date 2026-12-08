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
