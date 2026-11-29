# reels-tiktok-v2

Reels/TikTok videos (9:16, 1080x1920), made with the animation skills in `claude-animation-skills/`. Finished videos go in `output/`.

## Voiceover (the owner's standing instruction)

- Make every voiceover with **VoiceStudio**: https://github.com/debpalash/VoiceStudio
  - It is a local voice studio (AGPL-3.0 app) with a local API, MCP and a Docker/headless server. Its default engine is k2-fsa/OmniVoice, and the Model Manager offers other engines.
  - Model weights have their own licences. The default OmniVoice weights are non-commercial (CC-BY-NC). Check the licence of the engine you use, and tell the owner when a video may be monetised or made for a client.
- Narration is in Indonesian. The owner wants a natural, expressive **female** voice, not a flat TTS voice.
- Check every generated sentence by transcribing it (e.g. Whisper). Regenerate any sentence whose words come back wrong before using it.
- Time captions to the voice word by word.
