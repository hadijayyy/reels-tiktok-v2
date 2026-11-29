# Per-sentence Indonesian VO (edge-tts) with word timings; sentences joined with short pauses.
# usage: vo_id.py <script.json> <outdir> <voice> <rate> <pitch>
import sys, os, json, asyncio, subprocess, certifi
certifi.where = lambda: '/root/.ccr/ca-bundle.crt'
import edge_tts
src, out, voice, rate, pitch = sys.argv[1:6]
lines = json.load(open(src)); os.makedirs(out, exist_ok=True)
proxy = os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
async def one(i, text):
    c = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, proxy=proxy, boundary='WordBoundary')
    words = []
    with open(f'{out}/s{i:02d}.mp3', 'wb') as f:
        async for ch in c.stream():
            if ch['type'] == 'audio': f.write(ch['data'])
            elif ch['type'] == 'WordBoundary':
                words.append({'w': ch['text'], 's': ch['offset'] / 1e7, 'e': (ch['offset'] + ch['duration']) / 1e7})
    return words
async def main():
    allw, segs, t = [], [], 0.0
    for i, line in enumerate(lines):
        words = await one(i, line)
        wav = f'{out}/s{i:02d}.wav'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{out}/s{i:02d}.mp3', '-ac', '1', '-ar', '48000',
                        '-af', 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse', wav], check=True)
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav], capture_output=True, text=True).stdout)
        lead = words[0]['s'] if words else 0
        for w in words: allw.append({'w': w['w'], 's': round(t + w['s'] - lead, 3), 'e': round(t + w['e'] - lead, 3), 'line': i})
        segs.append({'i': i, 'start': round(t, 3), 'dur': round(dur, 3), 'text': line})
        gap = float(os.environ.get('GAP_Q', .32)) if line.rstrip().endswith(('?', '!')) else float(os.environ.get('GAP', .22))
        t += dur + gap
    with open(f'{out}/list.txt', 'w') as f:
        for s in segs:
            f.write(f"file 's{s['i']:02d}.wav'\n")
            gap = float(os.environ.get('GAP_Q', .32)) if s['text'].rstrip().endswith(('?', '!')) else float(os.environ.get('GAP', .22))
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'anullsrc=r=48000:cl=mono', '-t', str(gap), f"{out}/g{s['i']:02d}.wav"], check=True)
            f.write(f"file 'g{s['i']:02d}.wav'\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{out}/list.txt', '-c', 'pcm_s16le', f'{out}/vo.wav'], check=True)
    json.dump(allw, open(f'{out}/words.json', 'w'), ensure_ascii=False, indent=0)
    json.dump(segs, open(f'{out}/lines.json', 'w'), ensure_ascii=False, indent=1)
    print('total', round(t, 2), 's,', len(allw), 'words')
asyncio.run(main())
