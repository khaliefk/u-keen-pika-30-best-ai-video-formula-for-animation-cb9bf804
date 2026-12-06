# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/khaliefk/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/khaliefk/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A deterministic, stdlib-only Python program that writes a compact, repeatable formula for AI animation video to `/output/entry.txt` (fallback `./entry.txt`).

The formula locks three things across every scene:

- **Character:** one Milo description block, fixed seed 4217, and a Midjourney character reference (`--cref milo.png --cw 100`) carried verbatim into every prompt, built from a front/side/back character sheet.
- **Sound:** one ElevenLabs voice for Milo (Stability 65, Clarity 80, same meow sample), a constant rain loop at -18 dB, and a Suno gentle-piano plan at 70 BPM.
- **Quality:** 1080x1920 (9:16) at 24 fps, Pixar-style 3D only, Runway Gen-4 Motion 5, a WarmGold LUT, Topaz 2x upscale, H.264 at 16 Mbps.

It applies the formula scene by scene to *Milo the Orange Cat and the Rain Lantern* (3 scenes, 5 s each) and chains each scene's last frame into the next scene's first frame so consistency carries over.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Output is byte-identical across runs (976 characters, within the 1-1000 character gate).

## License

MIT. See [LICENSE](LICENSE).
