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
