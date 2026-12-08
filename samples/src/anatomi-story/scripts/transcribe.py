import sys, json
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[3] if len(sys.argv) > 3 else 'small', device='cpu', compute_type='int8')
import soundfile as sf, numpy as np
audio, sr = sf.read(sys.argv[1], dtype='float32')
segs, info = m.transcribe(audio, language='id', word_timestamps=True, vad_filter=False, beam_size=5)
words = []
for s in segs:
    print(f'[{s.start:.2f}-{s.end:.2f}] {s.text}')
    for w in s.words: words.append({'w': w.word.strip(), 's': round(w.start, 3), 'e': round(w.end, 3)})
json.dump(words, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
