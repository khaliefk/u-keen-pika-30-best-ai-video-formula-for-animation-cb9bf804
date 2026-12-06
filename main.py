#!/usr/bin/env python3
"""Best AI Video Formula for Animation - deterministic entry generator (stdlib only)."""
import os

ENTRY = (
"TOOLS Midjourney v6.1>Runway Gen-4>ElevenLabs>Suno v4>CapCut\n"
"TEMPLATE [Milo:small orange tabby,big green eyes,blue knitted scarf][ACTION][LIGHT] Pixar3D warm light --ar 9:16 --seed 4217 --cref milo.png --cw 100 neg:morph,extra limbs\n"
"STEPS 1 Sheet front/side/back seed4217 hero=milo.png 2 Keyframe/scene 3 Runway Img2Vid 1080x1920 24fps 5s Motion5 seed4217 chain last-frame 4 Voice+SFX+music 5 QC eyes/scarf/stripes regen drift\n"
"CHAR Milo block+seed4217+cref100+milo.png verbatim all scenes\n"
"SOUND Milo=1 ElevenLabs voice Stab65 Clar80 same meow sample; rain -18dB constant; Suno gentle piano 70BPM no vocal -14dB; chime S2 only\n"
"QUALITY 1080x1920 9:16 24fps Pixar3D Motion5 LUT WarmGold80% Topaz2x H264 16Mbps 3x5s=15s\n"
"S1 Milo wet street gentle rain unlit lantern dim light tracking shot\n"
"S2 Milo lantern gold glow rain=sparkles gold face slow push-in\n"
"S3 Milo+grey mouse+brown sparrow big umbrella share light wide static\n"
"CARRY S1end=S2start S2end=S3start change ACTION+LIGHT only"
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


if __name__ == "__main__":
    main()
