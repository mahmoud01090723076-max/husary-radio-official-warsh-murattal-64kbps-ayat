#!/usr/bin/env python3
"""Build the boundary table for one radio program.

One table per program, computed once from the master:

  1. the program's transcript (tr/<ref>.json) gives a time for every heard word;
  2. a global alignment (Needleman-Wunsch) maps those words onto the mushaf
     text, so one skipped word cannot shift everything after it;
  3. each ayah boundary is the centre of the pause just before that ayah's
     first word.

Every file is then cut from this table with end(N) = start(N+1), so no audio is
lost and none is repeated.  A word sitting on a boundary belongs whole to the
following file, because the cut is the silence centre before it.

usage: build_boundaries.py <ref> [--out plan/<ref>.json]
"""
import json, os, re, subprocess, sys, wave

import numpy as np

_SCRIPT = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.dirname(_SCRIPT)   # data files live one level above tools/
sys.path.insert(0, HERE)

import quran_ref as q  # noqa: E402


def norm_word(w):
    return q.norm_word(w)


def sk(w):
    w = norm_word(w)
    w = re.sub('[\u0627\u0648\u064a]', '', w)
    return re.sub(r'(.)\1+', r'\1', w)


def sim(a, b):
    if a == b:
        return 1.0
    if not a or not b:
        return 0.0
    if len(a) >= 3 and len(b) >= 3 and (a in b or b in a):
        return 0.7
    common = sum(1 for ch in set(a) if ch in b)
    return 0.55 * (2.0 * common / (len(set(a)) + len(set(b))))


def align(R, T):
    n, m = len(R), len(T)
    NEG = -1e9
    S = np.full((n + 1, m + 1), NEG, dtype=np.float32)
    P = np.zeros((n + 1, m + 1), dtype=np.int8)
    S[0, :] = 0.0
    S[:, 0] = 0.0
    gap = 0.55
    for i in range(1, n + 1):
        ri = R[i - 1]
        Si, Sp, Pi = S[i], S[i - 1], P[i]
        for j in range(1, m + 1):
            s = sim(ri, T[j - 1])
            d = Sp[j - 1] + (s if s >= 0.5 else -0.6)
            u = Sp[j] - gap
            l = Si[j - 1] - gap
            if d >= u and d >= l:
                Si[j], Pi[j] = d, 0
            elif u >= l:
                Si[j], Pi[j] = u, 1
            else:
                Si[j], Pi[j] = l, 2
    i, j, pairs = n, m, []
    while i > 0 and j > 0:
        p = P[i, j]
        if p == 0:
            if sim(R[i - 1], T[j - 1]) >= 0.5:
                pairs.append((i - 1, j - 1))
            i, j = i - 1, j - 1
        elif p == 1:
            i -= 1
        else:
            j -= 1
    pairs.reverse()
    return pairs


def manifest_row(ref):
    with open(os.path.join(HERE, 'manifest_mushaf.tsv')) as f:
        next(f)
        for line in f:
            p = line.rstrip('\n').split('\t')
            if len(p) > 9 and p[2] == ref:
                return {'n': int(p[0]), 'master': p[1] if p[1].endswith('.mp3') else None,
                        'ref': ref, 'fs': int(p[4]), 'fa': int(p[6]),
                        'ts': int(p[7]), 'ta': int(p[9])}
    raise SystemExit('no manifest row for ' + ref)


def master_path(ref):
    for l in open(os.path.join(HERE, 'masters_index.tsv')):
        p = l.rstrip('\n').split('\t')
        if len(p) > 2 and p[2] == ref:
            return os.path.join(HERE, 'masters', p[1])
    raise SystemExit('no master for ' + ref)


def silence_centres(path, min_len=0.28):
    w = '/tmp/bb.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-ac', '1', '-ar', '16000', w],
                   check=True)
    with wave.open(w) as f:
        pcm = np.frombuffer(f.readframes(f.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    n = 800
    env = np.sqrt(np.convolve(pcm ** 2, np.ones(n) / n, mode='same'))[::n]
    thr = max(0.008, float(np.percentile(env, 20)) * 0.8)
    runs, st = [], None
    for i, v in enumerate(env):
        if v < thr and st is None:
            st = i
        elif v >= thr and st is not None:
            if (i - st) * 0.05 >= min_len:
                runs.append((st + i) / 2.0 * 0.05)
            st = None
    if st is not None and (len(env) - st) * 0.05 >= min_len:
        runs.append((st + len(env)) / 2.0 * 0.05)
    return runs


def segname(s, a):
    return '%03d%03d.mp3' % (s, a)


def main():
    ref = sys.argv[1]
    outp = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else \
        os.path.join(HERE, 'plan', ref + '.json')
    row = manifest_row(ref)
    ayat = q.program_ayat(row['fs'], row['fa'], row['ts'], row['ta'])
    tw = json.load(open(os.path.join(HERE, 'tr', ref + '.json')))
    T = [sk(w) for _, w in tw]
    times = [t for t, _ in tw]
    G, owner = [], []
    for idx, (s, a) in enumerate(ayat):
        for w in q.words(s, a):
            G.append(sk(w))
            owner.append(idx)
    pairs = align(G, T)
    print('aligned %d of %d words (%.0f%%)' % (len(pairs), len(G), 100.0 * len(pairs) / max(1, len(G))))
    tmap = {}
    for gi, ti in pairs:
        tmap.setdefault(owner[gi], []).append(times[ti])
    starts = []
    for idx in range(len(ayat)):
        ts = tmap.get(idx)
        starts.append(min(ts) if ts else None)
    known = [(k, t) for k, t in enumerate(starts) if t is not None]
    for k in range(len(starts)):
        if starts[k] is None:
            prev = [x for x in known if x[0] < k]
            nxt = [x for x in known if x[0] > k]
            if prev and nxt:
                (k0, t0), (k1, t1) = prev[-1], nxt[0]
                starts[k] = t0 + (t1 - t0) * (k - k0) / float(k1 - k0)
            elif prev:
                starts[k] = prev[-1][1] + 3.0 * (k - prev[-1][0])
            elif nxt:
                starts[k] = max(0.0, nxt[0][1] - 3.0 * (nxt[0][0] - k))
            else:
                starts[k] = 0.0
    runs = silence_centres(master_path(ref))
    snapped = 0
    for k, t in enumerate(starts):
        best, bd = None, 9e9
        for c in runs:
            d = abs(c - t)
            if d < bd:
                best, bd = c, d
        if best is not None and bd <= 2.0:
            starts[k] = best
            snapped += 1
    prev = -1e9
    for k in range(len(starts)):
        starts[k] = max(starts[k], prev + 0.4)
        prev = starts[k]
    # where does the program's own audio end?  the last ayah runs to the pause
    # before «صدق الله العظيم», i.e. the first silence after its last word
    last_idx = len(ayat) - 1
    lastw = max([times[ti] for gi, ti in pairs if owner[gi] == last_idx] or [starts[-1]])
    prog_end = None
    for c in runs:
        if c > lastw + 0.4:
            prog_end = c
            break
    segs = []
    for idx, (s, a) in enumerate(ayat):
        if a == 1 and s not in (1, 9):
            # the basmala fills the gap between the previous ayah and this one
            if segs:
                # the basmala starts at the pause after the previous ayah's last
                # word.  Using the previous segment's start here would give that
                # ayah a zero-length file and delete it.
                # anchor on the basmala's own first word in the transcript, which
                # is far more reliable than the previous ayah's last aligned word
                # (the alignment can stretch that word into the basmala).
                tb = None
                lo = segs[-1]['start'] + 0.5
                for tt_, w_ in zip(times, [w for _, w in tw]):
                    if lo < tt_ < starts[idx] and sk(w_) == sk('بسم'):
                        tb = tt_
                        break
                if tb is not None:
                    cand = [c for c in runs if c < tb]
                    bstart = cand[-1] if cand else tb - 0.3
                else:
                    pw = [times[ti] for gi, ti in pairs if owner[gi] == idx - 1
                          and times[ti] < starts[idx] - 0.8]
                    lastw = max(pw) if pw else segs[-1]['start'] + 1.0
                    cand = [c for c in runs if lastw + 0.25 < c < starts[idx]]
                    bstart = cand[0] if cand else (lastw + starts[idx]) / 2.0
                bstart = max(bstart, segs[-1]['start'] + 0.5)
                bstart = min(bstart, starts[idx] - 0.3)
            else:
                bw = [times[ti] for gi, ti in pairs if owner[gi] == idx]
                bstart = max(0.0, starts[idx] - 11.0)
                for tw_, w_ in zip(times, [w for _, w in tw]):
                    if starts[idx] - 25 < tw_ < starts[idx] and sk(w_) == sk('بسم'):
                        cand = [c for c in runs if c < tw_]
                        bstart = cand[-1] if cand else bstart
                        break
            segs.append({'file': segname(s, 0), 'kind': 'basmala', 'surah': s, 'ayah': 0,
                         'start': round(bstart, 3), 'end': round(starts[idx], 3)})
        segs.append({'file': segname(s, a), 'kind': 'ayah', 'surah': s, 'ayah': a,
                     'start': round(starts[idx], 3), 'end': None})
    for i, sg in enumerate(segs):
        sg['end'] = round(segs[i + 1]['start'], 3) if i + 1 < len(segs) else sg.get('end')
    if segs[-1]['end'] is None and prog_end is not None:
        segs[-1]['end'] = round(prog_end, 3)
    os.makedirs(os.path.dirname(outp), exist_ok=True)
    json.dump(segs, open(outp, 'w'), ensure_ascii=False, indent=1)
    print('snapped %d/%d  segments %d  span %.1f-%.1f'
          % (snapped, len(starts), len(segs), segs[0]['start'], segs[-1]['end']))
    short = [s['file'] for s in segs if s['end'] - s['start'] < 0.5]
    if short:
        print('TOO SHORT:', short)


if __name__ == '__main__':
    main()
