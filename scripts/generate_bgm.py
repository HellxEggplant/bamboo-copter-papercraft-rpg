#!/usr/bin/env python3
"""
Generate a warm, looping Papercraft storybook BGM using Google Lyria 3.5
via the official google-genai Python SDK.

Usage:
  export GEMINI_API_KEY="your-key-here"
  python3 scripts/generate_bgm.py
"""
import base64
import os
import sys
from pathlib import Path
from google import genai

ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT / "assets" / "audio" / "bgm_lyria.mp3"

PROMPT = (
    "A warm, gentle, cozy 90-second instrumental background music loop for a handcrafted "
    "Chinese springtime papercraft pop-up storybook RPG set in a sunlit bamboo village. "
    "Played on soft felt piano, warm wooden marimba, plucked acoustic guitar, and subtle "
    "airy bamboo flute (dizi) accents. Calm, whimsical, playful, Ghibli-inspired curiosity, "
    "steady gentle tempo around 96 BPM, soft dynamics, no drums, no vocals, no lyrics, "
    "clean ending that loops smoothly as background music under voice narration."
)


def main():
    if not os.environ.get("GEMINI_API_KEY"):
        print("Error: GEMINI_API_KEY environment variable is not set.", file=sys.stderr)
        print('Run: export GEMINI_API_KEY="your_api_key" && python3 scripts/generate_bgm.py', file=sys.stderr)
        sys.exit(1)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    client = genai.Client()
    print("Composing BGM with Google Lyria 3.5 (lyria-3.5)...")
    interaction = client.interactions.create(
        model="lyria-3.5",
        input=PROMPT,
    )
    generated_audio = getattr(interaction, "output_audio", None)
    if not generated_audio or not getattr(generated_audio, "data", None):
        print("Error: No audio returned by Lyria 3.5.", file=sys.stderr)
        sys.exit(1)

    audio_bytes = generated_audio.data
    if isinstance(audio_bytes, str):
        audio_bytes = base64.b64decode(audio_bytes)
    OUT_PATH.write_bytes(audio_bytes)
    print(f"Saved Lyria 3.5 BGM to {OUT_PATH} ({len(audio_bytes) / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
