# Whisper words (audio/words_raw.json) -> engine/subs.json: corrected words grouped into subtitle chunks.
import json
W = json.load(open('audio/words_raw.json'))
fix = {23: 'separuh', 90: 'gaji', 101: 'Riwayat', 119: 'keuangan'}
merge = [(59, 60, '5,36%.'), (63, 64, '5%'), (88, 89, '30%'), (112, 113, 'dibeli'), (121, 122, 'bertahun-tahun')]
for i, w in fix.items(): W[i]['w'] = w
for a, b, txt in merge: W[a]['w'] = txt; W[a]['e'] = W[b]['e']; W[b] = None
W = [w for w in W if w]
# chunk: break after punctuation or at 5 words or a pause > .35 s
chunks, cur = [], []
for i, w in enumerate(W):
    cur.append(w)
    nxt = W[i + 1] if i + 1 < len(W) else None
    if w['w'][-1] in '.,' or len(cur) >= 5 or (nxt and nxt['s'] - w['e'] > .35) or not nxt:
        chunks.append({'s': cur[0]['s'], 'e': cur[-1]['e'], 'w': cur}); cur = []
# keep each chunk on screen until the next starts (max +.6 s)
for a, b in zip(chunks, chunks[1:]): a['hold'] = min(b['s'], a['e'] + .6)
chunks[-1]['hold'] = chunks[-1]['e'] + 1.0
json.dump(chunks, open('engine/subs.json', 'w'), ensure_ascii=False)
for c in chunks: print(f"{c['s']:5.2f} {' '.join(w['w'] for w in c['w'])}")
